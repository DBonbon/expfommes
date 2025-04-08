// pages/_app.js - DIAGNOSTIC VERSION
import '../index.css';
import { AuthProvider } from '../contexts/AuthContext';

// This will run on both client and server
console.log('+++++ _APP.JS MODULE LOADED +++++');

function MyApp({ Component, pageProps, router }) {
    
    return (
        <AuthProvider>
            <Component {...pageProps} />
        </AuthProvider>
    );
}

export default MyApp;