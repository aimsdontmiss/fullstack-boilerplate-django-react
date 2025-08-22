import React from 'react';
import '../static/nav.css';

const Nav = () => {
    return (
        <>
            <nav className="navbar">
                <input type="checkbox" id="menu-toggle" className="menu-toggle"/>
                <label htmlFor="menu-toggle" className="hamburger">&#9776;</label>
                <ul className="nav-links">
                    <li><a href="/">home</a></li>
                    <li><a href="#about">about</a></li>
                    <li><a href="/store">store</a></li>
                    <li><a href="#contact">contact</a></li>
                </ul>
            </nav>
        </>

    );
};

export default Nav;