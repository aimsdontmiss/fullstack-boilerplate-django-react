// import React from 'react';
// import './static/aside.css';
//
//
// const Aside = () => {
//     return (
//         <>
//             <input type="checkbox" className="filter-toggle" id="filter-toggle" />
//             <label htmlFor="filter-toggle" className="filter-button">☰ Filters</label>
//             <aside>
//                 <ul>
//                     <li><a>test</a></li>
//                     <li><a>test</a></li>
//                     <li><a>test</a></li>
//                     <li><a>test</a></li>
//                     <li><a>test</a></li>
//                 </ul>
//             </aside>
//         </>
//     );
// };
//
// export default Aside;



import React from 'react';
import './static/aside.css';

const Aside = () => {
    return (
        <div className="aside-container">
            <input type="checkbox" id="filter-toggle" className="filter-toggle" />
            <label htmlFor="filter-toggle" className="filter-button">→</label>

            <aside className="filter-panel">
                <ul>
                    <li><a className="filter-item" href="#">1. test</a></li>
                    <li><a className="filter-item" href="#">2. test</a></li>
                    <li><a className="filter-item" href="#">3. test</a></li>
                    <li><a className="filter-item" href="#">4. test</a></li>
                    <li><a className="filter-item" href="#">5. test</a></li>
                </ul>
            </aside>
        </div>
    );
};

export default Aside;
