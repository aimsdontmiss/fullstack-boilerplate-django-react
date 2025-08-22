import React from 'react';
import Nav from "./nav/Nav.jsx";
import './static/header.css';
import Banner from "./banner/Banner.jsx";
import Searchbar from "./nav/Searchbar.jsx";

const Header = () => {
    return (
        <>
            <header>
                <Banner />
                <div className="header-main">
                    <a href="/" className="nav-logo">LOGO</a>
                    <Searchbar />
                </div>
                <Nav />
            </header>
        </>

    );
};

export default Header;