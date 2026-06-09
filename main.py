from views.login import LoginWindow
from database.db import ensure_db
import sys

if __name__ == "__main__":
    ensure_db()
    print('DEBUG: starting app', file=sys.stderr)
    app = LoginWindow()
    print('DEBUG: created LoginWindow, entering mainloop', file=sys.stderr)
    try:
        app.mainloop()
    except Exception as e:
        import traceback
        traceback.print_exc()
    print('DEBUG: mainloop exited', file=sys.stderr)
