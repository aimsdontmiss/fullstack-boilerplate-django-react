import React, { useContext } from 'react';
import AuthContext from "../../context/AuthContext.jsx";
import './static/forms.css';




const LoginForm = () => {

    let { loginUser, user } = useContext(AuthContext);

    const handleLogin = (e) => {
        loginUser(e);
        console.log(user);
    };


    return (
        <>
            <form className="login-form" onSubmit={handleLogin}>
                <label htmlFor="username">Username: <input id="username" placeholder="Enter Username..." type="text" required/>
                </label>
                <label htmlFor="password">Password: <input id="password" placeholder="Enter Password..." type="password" required/>
                </label>
                <button id="login-btn" type="submit">Submit</button>
            </form>
        </>
    );
};

export default LoginForm;
