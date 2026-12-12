import bcrypt
import streamlit as st

# session_state keeps these alive across reruns
if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def register(username, password):
    if not username or not password:
        return False, "Username and password are required."
    if username in st.session_state.users:
        return False, "That username is taken."
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    st.session_state.users[username] = hashed
    return True, f"Registered {username}. You can log in now."


def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)


# Protected view: for a logged-in user the forms below never run
if st.session_state.logged_in:
    st.success(f"Welcome, {st.session_state.username}! This is the protected message.")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.rerun()
    st.stop()

st.title("Register or log in")

with st.form("register_form"):
    st.subheader("Register")
    r_user = st.text_input("Username", key="r_user")
    r_pass = st.text_input("Password", type="password", key="r_pass")
    r_submit = st.form_submit_button("Register")

if r_submit:
    ok, message = register(r_user, r_pass)
    if ok:
        st.success(message)
    else:
        st.error(message)

with st.form("login_form"):
    st.subheader("Log in")
    l_user = st.text_input("Username", key="l_user")
    l_pass = st.text_input("Password", type="password", key="l_pass")
    l_submit = st.form_submit_button("Log in")

if l_submit:
    if login(l_user, l_pass):
        st.session_state.logged_in = True
        st.session_state.username = l_user
        st.rerun()
    else:
        st.error("Invalid username or password.")