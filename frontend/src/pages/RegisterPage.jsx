import React from 'react';
import BaseCard from "../components/cards/BaseCard.jsx";
import './static/pages.css';
import LoginForm from "../components/forms/LoginForm.jsx";
import RegisterForm from "../components/forms/RegisterForm.jsx";


const RegisterPage = () => {
    return (
        <>
            <main>
                <BaseCard>
                    <h1>Register Page</h1>
                    <RegisterForm />
                </BaseCard>
            </main>
        </>
    );
};

export default RegisterPage;
