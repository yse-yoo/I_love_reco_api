from extensions import db
from models.user import Log

import json

def insert_log(user_id: int, message, role: str):
    # dictだったら文字列化する
    if isinstance(message, (dict, list)):
        message = json.dumps(message, ensure_ascii=False)

    log = Log(user_id=user_id, message=message, role=role)
    db.session.add(log)
    db.session.commit()
