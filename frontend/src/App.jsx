import './App.css';
import { BrowserRouter as Router } from "react-router-dom";
import { Routes, Route } from "react-router-dom";
import HomePage from "./pages/HomePage.jsx";
import Header from "./components/header/Header.jsx";
import Footer from "./components/footer/Footer.jsx";
import Aside from "./components/aside/Aside.jsx";
import CatPage from "./pages/CatPage.jsx";
import LoginPage from "./pages/LoginPage.jsx";
import {AuthProvider} from "./context/AuthContext.jsx";
import RegisterPage from "./pages/RegisterPage.jsx";


function App() {


  return (
    <>
      <Router>
          <AuthProvider>
              <Header />
              <Routes>
                  <Route path='/' element={<HomePage />} />
                  <Route path='/store' element={<CatPage />} />
                  <Route path='/login' element={<LoginPage />} />
                  <Route path='/register' element={<RegisterPage />} />
              </Routes>
              <Footer />
          </AuthProvider>
      </Router>
    </>
  )
}

export default App
