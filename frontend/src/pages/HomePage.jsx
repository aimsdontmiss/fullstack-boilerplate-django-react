import React, {useContext} from 'react';
import Hero from "../components/cards/Hero.jsx";
import './static/pages.css';
import Aside from "../components/aside/Aside.jsx";
import BaseCard from "../components/cards/BaseCard.jsx";
import AuthContext from "../context/AuthContext.jsx";

const HomePage = () => {

    let { user } = useContext(AuthContext);

    return (
        <>
            <main className={'home'}>
                { user ?
                    <h1>Hello {user.username}</h1>
                    :
                    <h1>HELLO WORLD !!!</h1>
                }
                <Hero />
                <BaseCard>
                    <article>
                        <h2>Main Article</h2>
                        <p>
                            Lorem ipsum dolor sit amet, consectetur adipiscing elit. Aliquam vitae turpis luctus,
                            porta sapien sit amet, venenatis orci. Sed pretium vulputate orci. Ut ac orci est.
                            Morbi urna ligula, auctor non euismod quis, luctus in lacus. Donec sed nulla neque.
                            Nunc sit amet laoreet leo. Integer luctus nulla lorem, nec feugiat dolor vehicula sit amet.
                            Duis ac diam fermentum, volutpat purus non, consequat arcu. Nullam ligula sapien, scelerisque
                            in malesuada eget, eleifend id nisi. Sed feugiat mi lectus, quis interdum ligula eleifend ac.
                            Maecenas vel efficitur nibh. Sed sit amet pharetra diam.
                        </p>
                    </article>
                </BaseCard>

            </main>
        </>
    );
};

export default HomePage;