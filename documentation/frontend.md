# fronted set up actions:


## adding packages:


install nodes:

    Invoke-WebRequest -Uri "https://nodejs.org/dist/v20.9.0/node-v20.9.0-x64.msi" -OutFile "C:\Users\yrfri\node-v20.9.0-x64.msi"

Install Node:

    Start-Process -FilePath "C:\Users\yrfri\node-v20.9.0-x64.msi" -Wait -ArgumentList "/quiet"


verify$.

    node -v
    npm -v

if doesn't work in pycharm add this:

    $env:PATH += ";C:\Program Files\nodejs\"

NB - with WSL it might be faster to run nodes on PowerShell rather than Ubuntu, 
unless some memory adjustment are made.

Style and co:

if react caroussel is needed:
    
    npm install react-responsive-carousel

since it comes with its own styling then import it to componenets:

    import 'react-responsive-carousel/lib/styles/carousel.min.css';


Design:

The approach of using LayoutPage to define the overall structure. 
It allows for a clean separation between the layout and page-specific content. 
Breaking down Header, PageContent, and Footer into smaller, manageable components 
aligns with React’s modular philosophy. The key is to keep LayoutPage as the central point for structural layout, 
while pages like ArticlePage focus solely on rendering their specific content.

that means that the BasePage is used to pass data not for layout or style purposes.



API to components:

since we work in SSR everything goes to the components. 

For the component to get the right prop, one should declare the prop, as it is 
named in the API and then pass it to the compenent that renders it
and so on, example:

Define the Prop in the Page Component: In the page component (e.g., ArticlePage), include the prop (body) in the propTypes and defaultProps, ensuring it matches the API's structure. This allows the page component to receive the data passed down from the server-side rendering.

Pass the Prop to the Rendering Component: In the page component's render method, pass the body prop to the component that will handle its rendering (e.g., a BodyContent component).

Create the Component to Handle the Prop: In the new component (e.g., BodyContent), define the propTypes and defaultProps for body. Within this component, you can structure how the body content is rendered, ensuring it properly reflects the data's format from the API.


## Styling:

- TailwindCSS
- NextUI
- FarmerMotion (later)

### TailWindCSS

TailwindCSS Setup:

    npm install -D tailwindcss postcss autoprefixer
    npx tailwindcss init


Paste this in tailwind.config.js:

    module.exports = {
      content: [
        './pages/**/*.{js,ts,jsx,tsx}', // Include all files in the pages directory
        './components/**/*.{js,ts,jsx,tsx}', // Include all files in the components directory
      ],
      theme: {
        extend: {},
      },
      plugins: [],
    }

 and add it to your global.css file.

    /* global.css */
    @tailwind base;  /* Includes Tailwind's base styles */
    @tailwind components; /* Includes Tailwind's component classes */
    @tailwind utilities; /* Includes Tailwind's utility classes */

Ensure to import the global.css file in your _app.js

// pages/_app.js
import '../styles/global.css'; 


In the current project classes are named with s.Container, s.Button, etc'
that allows a tailor made CSS, but it's more manual than TailWind

If you wish to modify and use Tailwind simply remove the className


for example:

rather than:
<div className={s.Container}>

change to:

 <div className="flex flex-col items-center justify-center bg-gray-100 p-6">

... and of course any other balance that works for you. 



## NextUI

Install NextUI

    npm install @nextui-org/react

Set Up NextUI in Your Project, add to _app.js:

// pages/_app.js
import { NextUIProvider } from '@nextui-org/react';
import '../styles/global.css'; // Your global styles if needed


close all ports on 3000 on power shell:

Get-NetTCPConnection -LocalPort 3000 | ForEach-Object {
    Stop-Process -Id (Get-Process -Id $_.OwningProcess).Id -Force
}


npm install react-world-flags
