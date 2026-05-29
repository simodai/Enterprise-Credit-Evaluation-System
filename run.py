import os
from __init__ import create_app

app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    debug = app.config.get('DEBUG', True)
    port = int(os.getenv('PORT', 5006))
    app.run(debug=debug, host='0.0.0.0', port=port)
