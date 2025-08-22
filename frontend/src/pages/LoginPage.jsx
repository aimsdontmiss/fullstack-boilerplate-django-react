import React from 'react';
import './static/pages.css';
import LoginForm from "../components/forms/LoginForm.jsx";
import BaseCard from "../components/cards/BaseCard.jsx";

const LoginPage = () => {



    return (
        <>
            <main>
                <BaseCard>
                    <h1>Login Page</h1>
                    <LoginForm />
                </BaseCard>
            </main>
        </>
    );
};

export default LoginPage;
