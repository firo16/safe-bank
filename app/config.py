from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name:str = 'SafeBank Simulator'
    environment:str ='Development'
    database_url: str = 'uzytkownicy.db'

    secret_key:str
    access_token_minutes:int = 15

    model_config = SettingsConfigDict(env_file='.env',
                                      env_file_encoding='utf-8',)

settings = Settings()


