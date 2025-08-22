import React from 'react';
import './static/cards.css';

const BaseCard = ({ children, className = '' }) => {
    return (
        <>

            <div className={`base-card ${className}`}>
                {children}
            </div>

        </>
    );
};

export default BaseCard;


