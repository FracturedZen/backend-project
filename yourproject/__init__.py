import os

from dotenv import load_dotenv
from flask import Flask

from yourproject.extensions import db, migrate


def create_app(config_name=None):
    load_dotenv()

    from yourproject.config import config_map

    env_name = config_name or os.environ.get("APP_ENV", "development")
    cfg_cls = config_map.get(env_name, config_map["development"])

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(cfg_cls)

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)

    from yourproject.main import main

    app.register_blueprint(main)

    print(f"Loaded config: {cfg_cls.__name__} (APP_ENV={env_name})")

    return app
