from flask import Flask, render_template, request, redirect, url_for

Locations_Site_App = Flask(__name__)

locations_list = [

    {
        'name': 'Location 1',
        'description': 'Description 1',
        'latitude': 1.0,
        'longitude': 1.0
    },
    {
        'name': 'Location 2',
        'description': 'Description 2',
        'latitude': 2.0,
        'longitude': 2.0
    }
    
]



@Locations_Site_App.route('/')
@Locations_Site_App.route('/home')
def home():
    return render_template('home.html', locations_list=locations_list)

@Locations_Site_App.route('/about')
def about():
    return render_template('about.html', title='About')


if __name__ == '__main__':
    Locations_Site_App.run(debug=True)