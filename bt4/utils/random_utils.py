import random
import string as st


def generate_assignment_code():

    chars = st.ascii_uppercase + st.digits

    code = "".join(
        random.choice(chars)
        for _ in range(4)
    )

    return "PY-" + code