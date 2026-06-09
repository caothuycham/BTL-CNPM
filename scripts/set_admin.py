import sqlite3
import hashlib
import os

DB = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'restaurant.db')
DB = os.path.normpath(DB)

pw = 'admin'
ph = hashlib.sha256(pw.encode('utf-8')).hexdigest()

conn = sqlite3.connect(DB)
cur = conn.cursor()
cur.execute('SELECT id FROM TAIKHOAN WHERE username=?', ('adpython main.pypython main.pymin',))
r = cur.fetchone()
if r:
    cur.execute('UPDATE TAIKHOAN SET password=? WHERE username=?', (ph, 'admin'))
    action = 'updated'
else:
    cur.execute('INSERT INTO TAIKHOAN (username, password, full_name) VALUES (?, ?, ?)', ('admin', ph, 'Administrator'))
    action = 'inserted'
conn.commit()
cur.execute('SELECT username FROM TAIKHOAN WHERE username=?', ('admin',))
row = cur.fetchone()
conn.close()
print(action, row[0] if row else None)
