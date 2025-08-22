import React from 'react';
import Aside from "../components/aside/Aside.jsx";
import BaseCard from "../components/cards/BaseCard.jsx";
// import './static/pages.css';



const CatPage = () => {
    return (
        <>
            <main className="cat-main">
                <Aside />
                <BaseCard>
                    <h1>Product Page</h1>
                    <section>
                        <p>lorem ipsum dolores</p>
                    </section>
                </BaseCard>
            </main>
        </>
    );
};

export default CatPage;
