// components/FeatureBlock/FeatureBlock.data.js
const FeatureBlockData = {
    sampleData: {
      title: "Feature Section Title",
      description: "This is a sample description for the feature section. It describes what this feature is about and why it matters to users.",
      image: {
        url: "https://via.placeholder.com/800x450",
        alt: "Feature Image",
        width: 800,
        height: 450
      },
      button_text: "Learn More",
      button_url: "/learn-more",
      background_color: "white",
      custom_bg_color: "",
      text_alignment: "left",
      button_position: "inline"
    },
    
    variations: [
      {
        title: "Left-aligned with inline button",
        value: {
          title: "Feature Section Title",
          description: "This is a sample description for the feature section.",
          image: {
            url: "https://via.placeholder.com/800x450",
            alt: "Feature Image",
            width: 800,
            height: 450
          },
          button_text: "Learn More",
          button_url: "/learn-more",
          background_color: "white",
          text_alignment: "left",
          button_position: "inline"
        }
      },
      {
        title: "Center-aligned with below button",
        value: {
          title: "Feature Section Title",
          description: "This is a sample description for the feature section.",
          image: {
            url: "https://via.placeholder.com/800x450",
            alt: "Feature Image",
            width: 800,
            height: 450
          },
          button_text: "Learn More",
          button_url: "/learn-more",
          background_color: "white",
          text_alignment: "center",
          button_position: "below"
        }
      },
      {
        title: "Gray background",
        value: {
          title: "Feature Section Title",
          description: "This is a sample description for the feature section.",
          image: {
            url: "https://via.placeholder.com/800x450",
            alt: "Feature Image",
            width: 800,
            height: 450
          },
          button_text: "Learn More",
          button_url: "/learn-more",
          background_color: "gray",
          text_alignment: "left",
          button_position: "inline"
        }
      }
    ]
  };
  
  export default FeatureBlockData;
