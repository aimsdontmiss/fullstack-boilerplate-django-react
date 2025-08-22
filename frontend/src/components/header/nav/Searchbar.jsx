import React from 'react';
// import '../static/searchbar.css';
import '../static/header.css';
import searchIcon from '../../../assets/images/search-icon.svg';




const Searchbar = () => {
    return (
        <>

            <form className="search-container">
                <img src={searchIcon} alt="Search" className="search-icon" />
                <input className="header-search" type="text" placeholder="Search.." name="search"/>
                {/*<button type="submit"><i className="fa fa-search"></i></button>*/}
            </form>


        </>
    );
};

export default Searchbar;
