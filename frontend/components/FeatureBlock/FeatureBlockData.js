// components/FeatureBlock/FeatureBlock.data.js
export const sampleFeatureBlockData = {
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
  };
  
  export const featureBlockVariations = [
    {
      title: "Left-aligned with inline button",
      value: {
        ...sampleFeatureBlockData,
        text_alignment: "left",
        button_position: "inline"
      }
    },
    {
      title: "Center-aligned with below button",
      value: {
        ...sampleFeatureBlockData,
        text_alignment: "center",
        button_position: "below"
      }
    },
    {
      title: "Right-aligned with custom background",
      value: {
        ...sampleFeatureBlockData,
        text_alignment: "right",
        background_color: "custom",
        custom_bg_color: "#f0f7ff"
      }
    },
    {
      title: "Gray background",
      value: {
        ...sampleFeatureBlockData,
        background_color: "gray"
      }
    },
    {
      title: "Blue background",
      value: {
        ...sampleFeatureBlockData,
        background_color: "blue" 
      }
    },
    {
      title: "Without image",
      value: {
        ...sampleFeatureBlockData,
        image: null
      }
    },
    {
      title: "Without button",
      value: {
        ...sampleFeatureBlockData,
        button_text: "",
        button_url: ""
      }
    }
  ];