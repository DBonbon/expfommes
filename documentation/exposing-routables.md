# Routable pages:

- Preface
- Set up a routable page
- Set up a Routable item
- Serialization
- Frontend
- @route method

## Preface:

Wagtail has a feature called routable pages which lets you serve different type of content from one page, it does this by letting you add custom routes onto a page.
We won't go into detail on how routable pages work since the Wagtail documentation on routable pages already does a excellent job, this guide will rather show you how to implement them in Pipit.

# Documentation: Setting Up Routable Pages with Serialization

## Overview

1. **Objective**: Create routable pages that display data from various models/snippets (e.g., `Product`, `GamePage`) and use serializers to render this data in API responses.
2. **Structure**: 
   - Models (`Product`, `GamePage`)
   - Routable pages (`ProductsPage`)
   - Serializers (`ProductDetailSerializer`, `ProductsPageSerializer`)

---

## 1. Initial Setup: Models and Serializers

### Step 1: Define Models for Content Snippets (e.g., Product, GamePage)

**Create models for different snippets or content types** that will be associated with pages. For example, `Product` could be defined as follows:

```python
from django.db import models
from wagtail.snippets.models import register_snippet
from django_extensions.db.fields import AutoSlugField
from wagtail.admin.panels import FieldPanel

@register_snippet
class Product(models.Model):
    name = models.CharField(max_length=255, help_text="The product name")
    slug = AutoSlugField(populate_from="name", editable=True)

    panels = [FieldPanel("name")]

    def __str__(self):
        return self.name
```

Similarly, create other models (e.g., `GamePage`, `Event`) based on your project requirements.

Register the Snippet for Admin Management:
Registering the snippet allows it to be managed directly from the Wagtail admin interface, enabling editors to add, modify, or delete categories easily.

Step 2: Create a Through Model to Link Snippet to the Page

NB - for organisation let's place it in the page model that gets these product

### Define a Through Model:
This model (e.g., GamePageGameCategory) will create a Many-to-Many relationship between GamePage and GameCategory.
Use ParentalKey on the page side and ForeignKey on the snippet side to define this connection.
Set unique_together to ensure each category is only associated once per page.


a. In the product_list.py we'll add a product model:
```
    from django.db import models
    from modelcluster.fields import ParentalKey
    from wagtail.admin.panels import FieldPanel
    from . product_list import Product
    
class GamePageProduct(models.Model):
    page = ParentalKey(
        "GamePage",
        on_delete=models.CASCADE,
        related_name="products"
    )
    product = models.ForeignKey(
        "Product",
        on_delete=models.CASCADE,
        related_name="game_pages"
    )

    panels = [
        FieldPanel("product"),
    ]

    class Meta:
        unique_together = ("page", "product")
            unique_together = ("page", "game_category")
```
Set Up Inline Panel:
Use InlinePanel on GamePage to allow categories to be added directly from the page editing interface.


### Step 2: Define Serializers for Each Model

For each model that you want to expose via API, define a corresponding serializer. This allows structured data to be included in the JSON response.

```
from rest_framework import serializers
from .models import Product, GamePage  # Replace with the actual paths to your models

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name', 'slug']

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = GamePage
        fields = ['title', 'intro', 'slug']
```

this was done in the product/categories.py page. 

---

## 2. Setting Up the Routable Page

### Step 3: Define the Routable Page Class

Define a routable page (e.g., `ProductsPage`) to serve as a central location to display and route content.

```
from wagtail.contrib.routable_page.models import RoutablePageMixin, route
from wagtail.models import Page
from django.shortcuts import get_object_or_404
from rest_framework.response import Response

class ProductsPage(RoutablePageMixin, Page):
    intro = models.TextField(blank=True, help_text="Describe the product theme")
    post_date = models.DateTimeField(verbose_name="Game date", default=datetime.datetime.today)

    content_panels = Page.content_panels + [
        FieldPanel('intro'),
    ]

    # Primary route for product listing
    @route(r'^$')
    def index_route(self, request, *args, **kwargs):
        products = Product.objects.all()
        context = {
            "request": request,
            "products": products
        }
        data = self.get_component_data(context=context)
        return Response(data)

    # Detail route for each product
    @route(r'^(?P<product_slug>[\w-]+)/$')
    def product_detail(self, request, product_slug=None, *args, **kwargs):
        product = get_object_or_404(Product, slug=product_slug)
        context = {
            "request": request,
            "product": product
        }
        data = self.get_component_data(
            context=context,
            component_name="ProductDetail",
            serializer_cls="ProductDetailSerializer",
        )
        return Response(data)
```
in pipit we also add it like this:

Declare a model that adds RoutablePageMixin and extends from our BasePage model. We do this by generating a new page python manage.py new_page --name=ProductList and then eidting it so it includes the RoutablePageMixin.
```
from rest_framework.request import Request
from rest_framework.response import Response
from wagtail.contrib.routable_page.models import RoutablePageMixin, route
from wagtail_headless_preview.models import HeadlessPreviewMixin

from main.base import BasePage

class ProductListPage(HeadlessPreviewMixin, RoutablePageMixin, BasePage):
    pass
```
Proceed to include a "index" route to our page.
```
class ProductListPage(HeadlessPreviewMixin, RoutablePageMixin, BasePage):

    @route(r'^$')
    def index_route(self, request, *args, **kwargs):
        data = self.get_component_data({"request": request})
        # Decide response depending if called through api or wagtail routing
        response_cls = Response if isinstance(request, Request) else JsonResponse
        return response_cls(data)
```

---

## 3. Extend with Additional Routable Pages and Serializers

### Step 4: Create a Serializer for the Routable Page

To include additional fields like SEO metadata, define a base serializer (e.g., `BasePageSerializer`) that other serializers can inherit from.

```
class BasePageSerializer(serializers.ModelSerializer):
    class Meta:
        fields = ['title', 'seo_title', 'search_description']
```

### Step 5: Create the Serializer for Detail View

Extend the base serializer with specific details for each routable page.

```
class ProductDetailSerializer(BasePageSerializer):  # Inherit BasePageSerializer for SEO fields
    product = serializers.SerializerMethodField()
    games = serializers.SerializerMethodField()

    class Meta:
        model = ProductsPage  # Link model to ProductsPage for SEO data
        fields = BasePageSerializer.Meta.fields + ['product', 'games']

    def get_product(self, _page):
        product = self.context["product"]
        return ProductSerializer(product).data

    def get_games(self, _page):
        product = self.context["product"]
        GamePage = apps.get_model('main', 'GamePage')
        games = GamePage.objects.filter(products__product=product)
        return GameSerializer(games, many=True).data
```

With this we have created a page, that will pick up and serve product a custom model on the route /my-page/products/x1000/ through another serializer.


---

## 4. Integrate and Test Routable Pages

### Step 6: Set Up and Test Routes

1. **Define New Routes**: Create additional routes in `ProductsPage` as needed.
2. **Use `get_component_data`**: Pass context data to the appropriate serializer based on the route.

### Step 7: Verify API Structure and SEO Fields

1. **Check the output of `ProductDetailSerializer`** to ensure it includes inherited SEO fields.
2. **Test routes** to confirm they respond correctly for both listing (`index_route`) and detail (`product_detail`) views.

---

## Additional Content Types

1. **Define new snippets/models** (e.g., `Event`, `Category`) similarly to `Product`.
2. **Add Serializer and Routes**: Define serializers and routes for each new model, following the same pattern.
3. **Use Dynamic Routing and Context Data**: Extend the routable page to accommodate these new models dynamically.

---

### Summary

This documentation outlines a flexible setup to add routable pages and expose various content types, including SEO and metadata fields. Use the structure in `ProductsPage` as a reference template for adding any future models and pages, allowing seamless integration and scalability across your Wagtail project.




Now comes the interesting bit, here we declare a subroute that will pick up a "product" and serve if on the page using a custom serializer called ProductListDetailSerializer.

We also instruct the view to use a new react component called ProductListDetail by setting a custom component_name in get_component_data.

#### main/pages/productlist.py
```
from django.shortcuts import get_object_or_404
...
from example_app.models import Product  # You will need to create this

...


class ProductListPage(HeadlessPreviewMixin, RoutablePageMixin, BasePage):
    ...

    @route(r'^products/(?P<slug>.+)/$')
    def product_detail(self, request, slug=None, *args, **kwargs):
        product = get_object_or_404(Product, slug=slug)

        context = {"request": request, "product": product}
        data = self.get_component_data(
            context=context,
            component_name="ProductListDetail",
            serializer_cls="main.pages.ProductListDetailSerializer",
        )

        # Decide response depending if called through api or wagtail routing
        response_cls = Response if isinstance(request, Request) else JsonResponse
        return response_cls(data)
```

In the example below we are referring to a new serializer called ProductListDetailSerializer in main/pages/productlist_serializer.py, the serializer extends on ProductListPageSerializer should look something like this.

#### main/pages/productlist_serializer.py
```
...
from example_app.serializer import ProductSerializer  # You will need to create this
...

class ProductListDetailSerializer(ProductListPageSerializer):
    product = serializers.SerializerMethodField()

    class Meta:
        model = ProductListPage
        fields = ProductListPageSerializer.Meta.fields + [
            "product",
        ]

    def get_product(self, _page):
        product = self.context.get("product")
        return ProductSerializer(product).data
```
With this we have created a page, that will pick up and serve product a custom model on the route /my-page/products/x1000/ through another serializer.


## Set up a Routable item

This guide outlines the steps to add a snippet (e.g., GameCategory) to a Wagtail page (GamePage) in a Next.js and Django project, allowing each page instance to display and manage its related items. This approach can be adapted for other types of snippets, such as products, events, or other categorization types.
Step 1: Define the Snippet Model

Create a Model for the Snippet:
Define a snippet model (e.g., GameCategory) and register it using the @register_snippet decorator. This snippet model will serve as a category item that can be linked to pages.
Include fields for relevant data, such as name and slug.
```
from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel
from django_extensions.db.fields import AutoSlugField

@register_snippet
class Product(models.Model):
    name = models.CharField(max_length=255, help_text="The product name")
    slug = AutoSlugField(populate_from="name", editable=True)

    panels = [
        FieldPanel("name"),
    ]

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"

```

## Serialization:


### the below serialization refers to the pages that displays the foreign - key
As this is an foreign key we need to create a field for the serialization

in fields/fields.py add:

class GameProductField(Field):
    def to_representation(self, products):
        try:
            return [
                {
                    "name": product.product.name,  # Use "product.product" to access the Product model
                    "slug": product.product.slug,
                    "id": product.product.id,
                }
                for product in products.all()
            ]
        except Exception:
            return []


then in game_serializer.py:
```
from fields.fields import GameProductField


class ChildPageSerializer(serializers.ModelSerializer):
    """ Serializer for child pages """
    class Meta:
        model = Page
        fields = ['id', 'title', 'url', 'full_url']  # Add any other fields you need

class GamePageSerializer(BasePageSerializer):
    ...
    products = GameProductField()
    
    class Meta:
        model = GamePage
        fields = [
            "intro",
            ...
            "products",
        ] + BasePageSerializer.Meta.fields
```

## Frontend

1. create a componenet, ex, category:
        npm run new:container CategoriesPage
        npm run new:container CategoryDetail

add them to lazycontainers.js

        npm run new Category

2. In the page list page add something like:
```
import React, { PureComponent } from 'react';
import { basePageWrap } from '../BasePage';
import s from './ProductsPage.module.css';
import PageContent from '../../components/PageContent';
import Product from '../../components/Product';
import PropTypes from 'prop-types';

class ProductsPage extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        products: [], // Default products to an empty array
    };

    static propTypes = {
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
        products: PropTypes.arrayOf(
            PropTypes.shape({
                name: PropTypes.string.isRequired,
                slug: PropTypes.string.isRequired,
            })
        ),
    };

    render() {
        const { seo, title, intro, products } = this.props;

        return (
            <PageContent title={title} intro={intro}>
                <div className={s.ProductsContainer}>
                    {products.map((product) => (
                        <Product key={product.slug} {...product} />
                    ))}
                </div>
            </PageContent>
        );
    }
}

export default basePageWrap(ProductsPage);
```

In the DetailCatgory create something like:

**the DetailCategory needs to match the name assigned in the backend**
```

// containers/ProductDetail/ProductDetail.js
import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import s from './ProductDetail.module.css';
import PageContent from '../../components/PageContent';
import Game from '../../components/Game';

class ProductDetail extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        product: {
            name: '',
            description: '',
        },
        games: [], // Default to an empty array if no games are associated
    };

    static propTypes = {
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
        product: PropTypes.shape({
            name: PropTypes.string.isRequired,
            description: PropTypes.string,
        }),
        games: PropTypes.arrayOf(
            PropTypes.shape({
                title: PropTypes.string.isRequired,
                intro: PropTypes.string,
                slug: PropTypes.string.isRequired,
            })
        ),
    };

    render() {
        const { seo, title, intro, product, games } = this.props;

        return (
            <PageContent title={title} intro={intro}>
                <div className={s.ProductDetailContainer}>
                    {/* Product Details */}
                    <h1 className={s.ProductName}>{product.name}</h1>
                    {product.description && <p className={s.ProductDescription}>{product.description}</p>}

                    {/* Associated Games */}
                    <div className={s.GamesContainer}>
                        <h2>Associated Games</h2>
                        {games.length > 0 ? (
                            games.map((game) => <Game key={game.slug} {...game} />)
                        ) : (
                            <p>No games associated with this product.</p>
                        )}
                    </div>
                </div>
            </PageContent>
        );
    }
}

export default basePageWrap(ProductDetail);

```
3. For the Page that is related to the Category or snippet, add the following iterates through the snippets:
```
Here's a brief guide on how to serialize, pass, and use a page URL from the backend API in your Next.js components for dynamic linking. This setup is applicable to situations where you need to dynamically construct and display links based on backend data.
Step 1: Serialize full_path from the Backend API

In your Django serializer (GameSerializer), add a full_path field to represent the relative path for each game page. This example demonstrates a serializer setup that includes full_path for each GamePage:
serializers.py

python

from . import ProductsPage
from .base_serializer import BasePageSerializer
from . import ProductsPage, ProductSerializer, GamePage
from rest_framework import serializers
from django.apps import apps  # Dynamically get GamePage model

class GameSerializer(serializers.ModelSerializer):
    full_path = serializers.SerializerMethodField()

    class Meta:
        model = GamePage  # Dynamically get GamePage model
        fields = ['title', 'intro', 'slug', 'full_path', 'seo_og_url']

    def get_full_path(self, obj):
        return obj.url  # This generates the relative path after the homepage

The full_path field now holds the relative URL (e.g., /en/my-authors/author1/game1/), which can be used for linking.
Step 2: Pass the Serialized full_path to the Frontend Component

In the ProductDetail component, use the games data (fetched from the backend) and pass each game’s full_path to the DetailSnippet component, which will display the link.
ProductDetail.js

javascript
```
// containers/ProductDetail/ProductDetail.js

import React, { PureComponent } from 'react';
import PropTypes from 'prop-types';
import { basePageWrap } from '../BasePage';
import s from './ProductDetail.module.css';
import PageContent from '../../components/PageContent';
import DetailSnippet from '../../components/DetailSnippet/DetailSnippet';

class ProductDetail extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        product: {
            name: '',
            description: '',
        },
        games: [],
    };

    static propTypes = {
        seo: PropTypes.shape({
            seoMetaRobots: PropTypes.shape({
                value: PropTypes.string,
            }),
        }),
        title: PropTypes.string.isRequired,
        intro: PropTypes.string,
        product: PropTypes.shape({
            name: PropTypes.string.isRequired,
            description: PropTypes.string,
        }),
        games: PropTypes.arrayOf(
            PropTypes.shape({
                title: PropTypes.string.isRequired,
                intro: PropTypes.string,
                slug: PropTypes.string.isRequired,
                full_path: PropTypes.string,
            })
        ),
    };

    render() {
        const { title, intro, product, games } = this.props;

        return (
            <PageContent title={title} intro={intro}>
                <div className={s.ProductDetailContainer}>
                    <h1 className="text-3xl font-bold mb-4">{product.name}</h1>
                    {product.description && <p className="text-neutralDark mb-6">{product.description}</p>}

                    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                        {games.length > 0 ? (
                            games.map((game) => (
                                <DetailSnippet
                                    key={game.slug}
                                    title={game.title}
                                    intro={game.intro}
                                    fullPath={game.full_path}  // Pass full_path directly
                                />
                            ))
                        ) : (
                            <p>No games associated with this product.</p>
                        )}
                    </div>
                </div>
            </PageContent>
        );
    }
}

export default basePageWrap(ProductDetail);
```

Step 3: Display the full_path as a Link in DetailSnippet

In DetailSnippet.js, use the fullPath prop to create a clickable link for each game. If fullPath is defined, it will display the link; otherwise, it shows a fallback message.
DetailSnippet.js

javascript
```
// components/DetailSnippet/DetailSnippet.js
import React from 'react';
import PropTypes from 'prop-types';
import Link from 'next/link';

const DetailSnippet = ({ title, intro, fullPath }) => {
    return (
        <div className="card">
            <div className="card-header">
                <h4>{title}</h4>
                <p dangerouslySetInnerHTML={{ __html: intro }}></p>
            </div>
            <div className="card-footer">
                {fullPath ? (
                    <Link href={fullPath} className="hover:text-accent font-semibold">
                        View Details
                    </Link>
                ) : (
                    <span>No link available</span>
                )}
            </div>
        </div>
    );
};

DetailSnippet.propTypes = {
    title: PropTypes.string.isRequired,
    intro: PropTypes.string,
    fullPath: PropTypes.string,  // Optional, for flexibility
};

export default DetailSnippet;
```

```
Summary:

Backend: Add full_path in the serializer.
Product Detail Component: Pass full_path to DetailSnippet.
Detail Snippet Component: Display full_path as a link.






Or any other frontend variation that coherent with the code. 



## @Roote methods:

1. The @route Decorator:

The @route decorator defines accessible endpoints within a page model, routing requests to specific functions like index_route.
It allows a single page to have multiple routes or "sub-URLs" with each route handling different aspects (e.g., displaying a product list at the root and specific product details at a different path).

ex: @route(r'^$')

This example takes the current slug of the page and decides how to serve it. 

Here:
```
@route(r'^test-reply/$')
def test_route_reply(self, request, *args, **kwargs):
    response_cls = Response if isinstance(request, Request) else HttpResponse
    return response_cls("test route reply")
```
it defines a route /page-slug/test-reply

which will then be served on the API. 

index_route is simply a method that serves as the endpoint for the root URL of the ProductsPage.


2. the @roote method

The route in calls often a method telling what do to whan it is called. 
```
@route(r'^$')
def index_route(self, request, *args, **kwargs):
    data = self.get_component_data({"request": request})
    response_cls = Response if isinstance(request, Request) else JsonResponse
    return response_cls(data)
```
    
here index_route, the method can, and often does, call a serializer to structure the response data. For instance, index_route could use a serializer to format the page data before responding.

the serializer is the get_component_data which is defined in the basepage. 


3. response_cls

The line response_cls = Response if isinstance(request, Request) else JsonResponse chooses between two types of responses depending on the request type:

Response (from Django Rest Framework) if the request is API-based.
JsonResponse if it’s a standard Django request.

Finally, response_cls(data) is returned, where data is the serialized JSON data created by get_component_data.


4. get_component_data:

get_component_data:

This method combines the component’s name and serialized data into a dictionary.
It calls to_dict with the context and serializer class to create this data.

to_dict:

This method loads the correct serializer, creates an instance of it with the ProductsPage data and context, and finally returns the serialized data as a dictionary.

