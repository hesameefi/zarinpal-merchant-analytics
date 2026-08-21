import os
import time
import duckdb

DATA_DIR = "/var/www/zarinpal-analytics/data"
DB_PATH = os.path.join(DATA_DIR, "zarinpal.duckdb")
CSV_PATH = "/var/www/starcoach/03_چالش_سوم_زرین_پال/dataset/challenge_data.csv.gz"

os.makedirs(DATA_DIR, exist_ok=True)

print("--- STARTING ZARINPAL DUCKDB INGESTION PIPELINE ---")
t0 = time.time()

con = duckdb.connect(DB_PATH)
con.execute("PRAGMA threads=4;")
con.execute("PRAGMA memory_limit='2GB';")

print("1. Ingesting raw CSV.GZ into columnar table 'transactions'...")
con.execute(f"""
CREATE OR REPLACE TABLE transactions AS 
SELECT 
    session_key::VARCHAR AS session_key,
    COALESCE(try_seq, 0)::INTEGER AS try_seq,
    terminal_key::VARCHAR AS terminal_key,
    merchant_key::VARCHAR AS merchant_key,
    category_id::VARCHAR AS category_id,
    COALESCE(category_title, 'سایر')::VARCHAR AS category_title,
    COALESCE(amount, 0)::BIGINT AS amount,
    COALESCE(adjusted_fee, 0)::BIGINT AS adjusted_fee,
    session_status::VARCHAR AS session_status,
    COALESCE(try_status, 'NoAttempt')::VARCHAR AS try_status,
    COALESCE(switch_response_code, '')::VARCHAR AS switch_response_code,
    COALESCE(psp_code, 'Unknown')::VARCHAR AS psp_code,
    COALESCE(issuer_bank_code, 'Unknown')::VARCHAR AS issuer_bank_code,
    COALESCE(payer_card_key, '')::VARCHAR AS payer_card_key,
    COALESCE(verify_type, 'Automated')::VARCHAR AS verify_type,
    TRY_CAST(init_time_ms AS INTEGER) AS init_time_ms,
    TRY_CAST(verify_time_ms AS INTEGER) AS verify_time_ms,
    TRY_CAST(created_at AS TIMESTAMP) AS created_at,
    TRY_CAST(try_created_at AS TIMESTAMP) AS try_created_at,
    TRY_CAST(verified_at AS TIMESTAMP) AS verified_at,
    TRY_CAST(settled_at AS TIMESTAMP) AS settled_at,
    TRY_CAST(expire_in AS TIMESTAMP) AS expire_in
FROM read_csv('{CSV_PATH}', 
    header=true, 
    auto_detect=true,
    null_padding=true,
    ignore_errors=true);
""")

count_rows = con.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
print(f"   -> Table 'transactions' created with {count_rows:,} rows in {time.time()-t0:.2f}s.")

print("2. Creating high-performance indexes...")
con.execute("CREATE INDEX IF NOT EXISTS idx_tx_merchant ON transactions (merchant_key);")
con.execute("CREATE INDEX IF NOT EXISTS idx_tx_psp_bank ON transactions (psp_code, issuer_bank_code);")
con.execute("CREATE INDEX IF NOT EXISTS idx_tx_category ON transactions (category_id);")
con.execute("CREATE INDEX IF NOT EXISTS idx_tx_session ON transactions (session_key);")

print("3. Precomputing Materialized View: 'mv_session_summary'...")
con.execute("""
CREATE OR REPLACE TABLE mv_session_summary AS
SELECT 
    session_key,
    ANY_VALUE(merchant_key) AS merchant_key,
    ANY_VALUE(terminal_key) AS terminal_key,
    ANY_VALUE(category_id) AS category_id,
    ANY_VALUE(category_title) AS category_title,
    ANY_VALUE(amount) AS amount,
    ANY_VALUE(adjusted_fee) AS adjusted_fee,
    ANY_VALUE(session_status) AS session_status,
    ANY_VALUE(created_at) AS created_at,
    COUNT(*) AS total_tries,
    COUNT(CASE WHEN try_status = 'Verified' THEN 1 END) > 0 AS is_verified,
    COUNT(CASE WHEN try_status = 'Paid' THEN 1 END) > 0 AS is_paid,
    MAX(try_created_at) AS last_try_at
FROM transactions
GROUP BY session_key;
""")

print("4. Precomputing Materialized View: 'mv_psp_matrix' (PSP vs Bank Routing Performance)...")
con.execute("""
CREATE OR REPLACE TABLE mv_psp_matrix AS
SELECT 
    psp_code,
    issuer_bank_code,
    COUNT(*) AS total_attempts,
    COUNT(CASE WHEN try_status = 'Verified' THEN 1 END) AS verified_count,
    COUNT(CASE WHEN try_status = 'Failed' THEN 1 END) AS failed_count,
    ROUND(COUNT(CASE WHEN try_status = 'Verified' THEN 1 END) * 100.0 / NULLIF(COUNT(*), 0), 2) AS success_rate,
    ROUND(AVG(init_time_ms), 1) AS avg_init_latency,
    ROUND(AVG(verify_time_ms), 1) AS avg_verify_latency,
    SUM(CASE WHEN try_status = 'Verified' THEN amount ELSE 0 END) AS verified_gmv,
    SUM(CASE WHEN try_status = 'Failed' THEN amount ELSE 0 END) AS failed_gmv
FROM transactions
WHERE psp_code != 'Unknown' AND issuer_bank_code != 'Unknown'
GROUP BY psp_code, issuer_bank_code;
""")

print("5. Precomputing Materialized View: 'mv_hourly_trends'...")
con.execute("""
CREATE OR REPLACE TABLE mv_hourly_trends AS
SELECT 
    date_trunc('hour', created_at) AS hour_ts,
    strftime(created_at, '%Y-%m-%d') AS day_str,
    strftime(created_at, '%H:00') AS hour_str,
    COUNT(*) AS total_sessions,
    COUNT(CASE WHEN session_status = 'Verified' THEN 1 END) AS verified_sessions,
    SUM(CASE WHEN session_status = 'Verified' THEN amount ELSE 0 END) AS gmv,
    ROUND(COUNT(CASE WHEN session_status = 'Verified' THEN 1 END) * 100.0 / COUNT(*), 2) AS success_rate
FROM mv_session_summary
WHERE created_at IS NOT NULL
GROUP BY 1, 2, 3
ORDER BY 1;
""")

print("6. Precomputing Materialized View: 'mv_merchant_leaderboard'...")
con.execute("""
CREATE OR REPLACE TABLE mv_merchant_leaderboard AS
SELECT 
    merchant_key,
    ANY_VALUE(category_title) AS category_title,
    COUNT(*) AS total_sessions,
    COUNT(CASE WHEN session_status = 'Verified' THEN 1 END) AS verified_sessions,
    ROUND(COUNT(CASE WHEN session_status = 'Verified' THEN 1 END) * 100.0 / COUNT(*), 2) AS success_rate,
    SUM(CASE WHEN session_status = 'Verified' THEN amount ELSE 0 END) AS total_gmv,
    ROUND(AVG(amount), 0) AS avg_ticket_size,
    COUNT(DISTINCT terminal_key) AS terminals_count
FROM mv_session_summary
GROUP BY merchant_key
ORDER BY total_gmv DESC;
""")

print(f"--- PIPELINE COMPLETED SUCCESSFULLY IN {time.time()-t0:.2f} SECONDS! ---")

# Quick test query
print("\n--- TEST QUERY: EXECUTIVE SUMMARY ---")
summary = con.execute("""
SELECT 
    COUNT(*) AS total_sessions,
    COUNT(CASE WHEN session_status = 'Verified' THEN 1 END) AS verified_sessions,
    ROUND(COUNT(CASE WHEN session_status = 'Verified' THEN 1 END) * 100.0 / COUNT(*), 2) AS success_rate_pct,
    SUM(CASE WHEN session_status = 'Verified' THEN amount ELSE 0 END) AS total_verified_gmv,
    SUM(adjusted_fee) AS total_adjusted_fee,
    ROUND(AVG(total_tries), 2) AS avg_tries_per_session
FROM mv_session_summary;
""").fetchone()

print(f"Total Sessions: {summary[0]:,}")
print(f"Verified Sessions: {summary[1]:,}")
print(f"Success Rate: {summary[2]}%")
print(f"Total GMV: {summary[3]:,} Rials (~{summary[3]/10_000_000:,.1f} Million Tomans)")
print(f"Avg Tries/Session: {summary[5]}")

con.close()
