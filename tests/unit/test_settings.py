import pytest
from pydantic import ValidationError

from src.config.settings import get_settings


@pytest.fixture(autouse=True)
def clear_settings_cache():
    """每個測試執行前，清除 get_settings 的快取，確保測試間不受影響"""
    get_settings.cache_clear()


def test_settings_load_success(monkeypatch):
    """測試正常載入 GEMINI_API_KEY 的情境"""
    monkeypatch.setenv("GEMINI_API_KEY", "test_api_key_123")
    
    # 執行與驗證
    settings = get_settings()
    assert settings.GEMINI_API_KEY == "test_api_key_123"


def test_settings_missing_api_key_raises_error(monkeypatch):
    """測試缺少 GEMINI_API_KEY 時應拋出 ValidationError"""
    # 確保環境變數中沒有 GEMINI_API_KEY
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    
    # 也需要清空或避免讀取到本地真實的 .env 檔，可以透過將 env_file 設為空來模擬
    # 或 monkeypatch pydantic_settings 行為。最簡單的方式是修改目前 class 的 model_config
    # 不過在單元測試中，如果執行環境真的有 .env 檔，會影響測試結果。
    # 為了確保測試隔離，可以暫時覆寫 model_config
    
    from src.config.settings import Settings
    original_model_config = Settings.model_config.copy()
    Settings.model_config["env_file"] = None
    
    try:
        with pytest.raises(ValidationError) as excinfo:
            get_settings()
        
        assert "GEMINI_API_KEY" in str(excinfo.value)
    finally:
        Settings.model_config = original_model_config
