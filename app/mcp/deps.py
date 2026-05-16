from app.core.security import decode_token

def get_current_user_id(token):
    user_id = decode_token(token).get("sub")
    return user_id
