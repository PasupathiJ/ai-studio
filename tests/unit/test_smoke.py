def test_api_package_is_importable():
    import apps.api

    assert apps.api is not None
