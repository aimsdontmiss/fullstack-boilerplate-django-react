from django.core.cache import cache;
import datetime;



def store_jwt(user_id, jti, exp):
    """
    user_id: the logged in user
    jti: unique JWT id (can be in claims)
    exp: expiration timestamp (epoch)
    """
    ttl = exp - int(datetime.datetime.now().timestamp())
    cache.set(f"jwt:{jti}", {"user_id": user_id, "valid": True}, timeout=ttl)

