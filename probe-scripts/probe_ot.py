"""
Ad-hoc server probe scripts.
Bypasses shell heredoc truncation by being deployed via GitHub.
Run: python3 probe_ot.py
"""
import os
import oracledb
import sys

WALLET_DIR = "/var/www/html/sns-interface/oracle_wallet"
IC_LIB_DIR = "/opt/oracle/instantclient_23_26"
ORACLE_USER = "ADMIN"
ORACLE_PASSWORD = "1903313.Cb.237527"
ORACLE_DSN = "svnbraindb_high"

os.environ["TNS_ADMIN"] = WALLET_DIR

try:
    oracledb.init_oracle_client(lib_dir=IC_LIB_DIR, config_dir=WALLET_DIR)
    print(f"[INIT] Thick mode client initialized from {IC_LIB_DIR}")
except Exception as e:
    print(f"[INIT WARN] Thick init failed: {e}")

print(f"[CONNECT] user={ORACLE_USER} dsn={ORACLE_DSN} wallet={WALLET_DIR}")

try:
    conn = oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        dsn=ORACLE_DSN,
    )
    print(f"[OK] Connected. Server version: {conn.version}")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM sns_neurons")
    print(f"[OK] sns_neurons row count: {cursor.fetchone()[0]}")
    cursor.execute("""
        SELECT memory_id,
               SDO_GEOM.GET_WKT(position_3d)
        FROM sns_spatial_memories
        WHERE ROWNUM <= 3
    """)
    for row in cursor.fetchall():
        print(f"[MEM] id={row[0]} wkt={row[1]}")
    cursor.close()
    conn.close()
    print("[DONE] All checks passed.")
except Exception as e:
    print(f"[FAIL] {e}")
    sys.exit(1)
