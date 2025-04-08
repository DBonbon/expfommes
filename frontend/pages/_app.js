// pages/_app.js - DIAGNOSTIC VERSION
import '../index.css';
import { AuthProvider } from '../contexts/AuthContext';

// This will run on both client and server
console.log('+++++ _APP.JS MODULE LOADED +++++');

function MyApp({ Component, pageProps, router }) {
    // This will run on the client
    console.log('+++++ _APP.JS RENDERING +++++');
    console.log('CURRENT ROUTE:', router.pathname);
    console.log('ROUTE QUERY:', router.query);
    console.log('PAGE PROPS KEYS:', Object.keys(pageProps));
    
    return (
        <AuthProvider>
            <Component {...pageProps} />
        </AuthProvider>
    );
}

export default MyApp;