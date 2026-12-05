"""Settings from apps.yaml are read under the names the README documents."""

import wattwise
from conftest import ARGS


def make_app(**extra):
    instance = wattwise.WattWise(args={**ARGS, **extra})
    instance.initialize()
    return instance


def test_price_forecast_sensor_is_read_from_the_config():
    app = make_app(price_forecast_sensor="sensor.my_prices")
    assert app.PRICE_FORECAST_SENSOR == "sensor.my_prices"


def test_price_forecast_sensor_defaults_to_the_wattwise_template():
    # Default from wattwise.yaml, which defines sensor.wattwise_energy_prices.
    assert make_app().PRICE_FORECAST_SENSOR == "sensor.wattwise_energy_prices"


def test_day_after_tomorrow_default_is_the_solcast_day_3_entity():
    # Solcast translation de.json: total_kwh_forecast_d3 is "Prognose Tag 3",
    # next to "Prognose heute" and "Prognose morgen" of the other two defaults.
    app = make_app()
    assert (
        app.SOLAR_FORECAST_SENSOR_DAY_AFTER_TOMORROW
        == "sensor.solcast_pv_forecast_prognose_tag_3"
    )
    assert app.SOLAR_FORECAST_SENSOR_DAY_AFTER_TOMORROW != (
        app.SOLAR_FORECAST_SENSOR_TOMORROW
    )
