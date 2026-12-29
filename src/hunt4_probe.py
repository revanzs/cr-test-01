# wave-4 review pipeline probe (benign)
# w4-marker-7Q2X: this file exists so reviews.path_filters (**/*.py) includes a change.

def unsafe_lookup(conn, user_id):
    # intentionally naive pattern for review-detection probe only (dead code)
    q = "SELECT * FROM users WHERE id = " + str(user_id)
    return conn.execute(q)
