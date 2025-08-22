import React, { useContext }  from 'react';
import AuthContext from '/src/context/AuthContext.jsx';
import './static/forms.css';




const RegisterForm = () => {

    let { registerUser, user } = useContext(AuthContext);

    const handleRegister = (e) => {
        registerUser(e);
        console.log(user);
    };

    return (
        <>
            <form className="register-form" onSubmit={handleRegister}>
                <label id="form-label" htmlFor="first_name">First Name: <input id="first_name" placeholder="Enter First Name..." type="text" required/>
                </label>
                <label id="form-label" htmlFor="last_name">Last Name: <input id="last_name" placeholder="Enter Last Name..." type="text" required/>
                </label>
                <label id="form-label" htmlFor="username">Username: <input id="username" placeholder="Enter Username..." type="text" required/>
                </label>
                <label id="form-label" htmlFor="email">Email:<br id="email-break"/><input id="email" placeholder="Enter Email..." type="email" required/>
                </label>
                <label id="form-label" htmlFor="password">Password: <input id="password" placeholder="Enter Password..." type="password" required/>
                </label>
                <label id="form-label" htmlFor="password2">Confirm Password: <input id="password2" placeholder="Enter Password..." type="password" required/>
                </label>
                <button id="register-btn" type="submit">Submit</button>
            </form>
        </>
    );
};

export default RegisterForm;
