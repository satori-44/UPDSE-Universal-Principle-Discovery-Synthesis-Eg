import os
import tempfile

_fd, _path = tempfile.mkstemp(prefix="updse-test-", suffix=".sqlite3")
os.close(_fd)
os.environ["UPDSE_DB_PATH"] = _path
