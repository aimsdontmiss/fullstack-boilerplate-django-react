import React, { useContext } from 'react';
import '../static/banner.css';
import AuthContext from "../../../context/AuthContext.jsx";

const Banner = () => {

    let { user, logoutUser } = useContext(AuthContext);

    return (
        <>
            <nav className="user-banner">
                { user ?
                    <span>
                        <a href="#">{user.username}</a> |
                        <a onClick={logoutUser}> logout</a>
                    </span>
                    :
                    <span>
                        <a href="/login">Login |</a>
                        <a href="/register"> Register</a>
                    </span>
                }
            </nav>
            <section>
                <div className="header-banner">Welcome to my test store!</div>
            </section>
        </>

    );
};

export default Banner;
