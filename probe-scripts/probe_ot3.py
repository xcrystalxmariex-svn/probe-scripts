"""probe_ot3.py - test SDO point extraction methods."""
import oracledb, os
from dotenv import load_dotenv
load_dotenv('/var/www/html/sns-interface/config.env')
lib = '/opt/oracle/instantclient_23_26'
wallet = '/var/www/html/sns-interface/oracle_wallet'
ora = oracledb.init_oracle_client(lib_dir=lib, config_dir=wallet)
c = oracledb.connect(user=os.environ['ORACLE_USER'], password=os.environ['ORACLE_PASSWORD'], dsn=os.environ['ORACLE_DSN'])
cur = c.cursor()
# Test: try the four SDO point extraction methods on the
sql = """SELECT memory_id, content,
SDO_GEOM.SDO_POINT.X AS m1_pt_x,
SDO_POINT.X AS m2_x,
t.SDO_POINT.X AS m3_x,
position_3d.SDO_POINT.X AS m4_x
FROM sns_spatial_memories t
WHERE ROWNUM <= 1
ORDER BY memory_id"""
cur.execute(sql)
if cur.description is None:
    print('NO ROWS OR EXEC FAILED')
    import sys; sys.exit(1)
cols = [d[0] for d in cur.description]
print('COLS:', cols)
row = cur.fetchone()
for c, v in zip(cols, row):
    print(f'  {c}: {repr(v)}')