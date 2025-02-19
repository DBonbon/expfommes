// __mocks__/containers/categoriesPageMockData.js

/**
 * Mock data specifically for CategoriesPage component tests
 * Based on the actual CategoriesPage PropTypes
 */
export const categoriesPageMockData = {
    seo: {
      seoHtmlTitle: "Test Categories Page",
      seoMetaDescription: "Browse all categories",
      seoOgTitle: "Categories",
      seoOgDescription: "Find all categories",
      seoMetaRobots: {
        value: "index, follow"
      },
      canonicalLink: "https://test.com/categories"
    },
    title: "Browse Categories",
    intro: "Explore all our product categories",
    products: [
      {
        name: "Action Games",
        slug: "action-games",
        children: [
          { name: "Adventure", slug: "adventure" },
          { name: "Shooters", slug: "shooters" }
        ]
      },
      {
        name: "Strategy Games",
        slug: "strategy-games",
        children: [
          { name: "Turn-based", slug: "turn-based" },
          { name: "Real-time", slug: "real-time" }
        ]
      },
      {
        name: "Role-playing Games",
        slug: "rpg",
        children: []
      }
    ],
    articles: [
      {
        title: "Top Games of 2025",
        intro: "Discover the most popular games this year",
        slug: "top-games-2025",
        seoOgUrl: "https://test.com/articles/top-games-2025",
        fullPath: "/articles/top-games-2025"
      },
      {
        title: "Upcoming Releases",
        intro: "Stay ahead with our upcoming game releases",
        slug: "upcoming-releases",
        seoOgUrl: "https://test.com/articles/upcoming-releases",
        fullPath: "/articles/upcoming-releases"
      },
      {
        title: "Gaming Hardware Guide",
        intro: "Find the best gaming hardware for your setup",
        slug: "gaming-hardware",
        seoOgUrl: "https://test.com/articles/gaming-hardware",
        fullPath: "/articles/gaming-hardware"
      }
    ],
    sidebarTitle: "Browse By Category",
    sidebarCollapseBtn: "Collapse All",
    sidebarExtendBtn: "Expand All"
  };