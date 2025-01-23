# Serialization


Generally to serialize an item follow this:

If the item is a model attribute:

    add it to the fields list in the serializer_page

Else:

i.e. for foreign links or other connections:

1. Create a field for it:

from rest_framework import serializers
...
games = serializers.SerializerMethodField()


2. Create a method to retreive these items

ex:

    def get_games(self, obj):
        # Get GamePage model dynamically
        GamePage = apps.get_model('main', 'GamePage')
        # Get the current language from the request context
        current_locale = self.context["request"].LANGUAGE_CODE
        # Filter GamePage instances by the current language
        games = GamePage.objects.filter(locale__language_code=current_locale)
        return GameSerializer(games, many=True).data


3. update the context:

```
class Meta:
    model = ProductsPage
    fields = BasePageSerializer.Meta.fields + ["intro", "products", "games"]
```




## Syntax:


1. games = serializers.SerializerMethodField()

**The SerializerMethodField()**
is a special field in Django Rest Framework (DRF) serializers that dynamically computes its value using a method.

When you define games = serializers.SerializerMethodField(), DRF expects a method named get_games(self, obj) to supply the value for the games field.

So, SerializerMethodField essentially:

* Links the field games in fields to the get_games method by convention.
* Invokes get_games automatically when serializing, without directly calling it.

2. def get_games(self, obj):

The get_games method is executed whenever you access or serialize the games field.

* self: Refers to the serializer instance (ProductsPageSerializer).
* obj: Refers to the object being serialized, in this case, a ProductsPage instance. While obj isn’t directly used in this method, it’s available if you need data from the serialized page.


3. apps.get_model('main', 'GamePage')

This line:

Uses Django’s apps.get_model to load models dynamically, which is helpful in large applications.
* apps is imported from django.apps and provides functions to access models indirectly.
* 'main' is the app label (usually the app name where GamePage is defined).
* 'GamePage' is the model name.

This pattern makes the code flexible, allowing Django to find the model even if it’s moved or redefined.

4. current_locale = self.context["request"].LANGUAGE_CODE

* self.context["request"]: 
The ```context``` dictionary is passed when instantiating the serializer, containing request-related data.
    
* LANGUAGE_CODE: A Django constant (**hence uppercase**) that stores the active language for the request, e.g., "en" for English. It’s automatically accessible on the request object **when Django’s localization middleware is active**.




## frontend:

for this to work in frontend, you need:
o include games in ProductsPage.js, you’ll need to:

* Accept the games prop in ProductsPage.js.
* Map over the games array to render each game using DetailSnippet.js.

Example:

1. Updates to ProductsPage.js

* Add games to the defaultProps and propTypes to expect the data structure.
* Update the render method to conditionally display games if they’re available.

```
class ProductsPage extends PureComponent {
    static defaultProps = {
        seo: { seoMetaRobots: { value: '' } },
        title: '',
        intro: '',
        products: [],
        games: [],  // Accept games as a default empty array
    };

```

```
    static propTypes = {
        ...
        title: PropTypes.string.isRequired,
        ...
        games: PropTypes.arrayOf(
            PropTypes.shape({
                title: PropTypes.string.isRequired,
                intro: PropTypes.string,
                slug: PropTypes.string.isRequired,
                full_path: PropTypes.string,
            })
        ),
    };
```

Map over it...:

```
    render() {
        const { title, intro, products, games } = this.props;

        ...
                {/* Display all games in the selected language */}
                <div className={s.GamesContainer}>
                    <h2 className="">Available Games</h2>
                    {games.length > 0 ? (
                        games.map((game) => (
                            <DetailSnippet
                                key={game.slug}
                                title={game.title}
                                intro={game.intro}
                                fullPath={game.fullPath}
                            />
                        ))
                    ) : (
                        <p>No games available in this language.</p>
                    )}
                </div>
            ...
        );
    }
}
```
