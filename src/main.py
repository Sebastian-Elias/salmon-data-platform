from src.config.database import get_engine
from src.extract.exchange_rates.exchange_rate_extractor import ExchangeRateExtractor
from src.extract.exchange_rates.usd_nok_extractor import UsdNokExtractor
from src.extract.salmon_prices.salmon_price_extractor import SalmonPriceExtractor
from src.transform.exchange_rates.exchange_rate_transformer import ExchangeRateTransformer
from src.transform.exchange_rates.usd_nok_transformer import UsdNokTransformer
from src.transform.salmon_prices.salmon_price_transformer import SalmonPriceTransformer
from src.load.exchange_rates.exchange_rate_loader import ExchangeRateLoader
from src.load.exchange_rates.usd_nok_loader import UsdNokLoader
from src.load.salmon_prices.salmon_price_loader import SalmonPriceLoader


def run_exchange_rates(engine):
    df = ExchangeRateExtractor().extract()
    df = ExchangeRateTransformer().transform(df)
    ExchangeRateLoader(engine).load(df)


def run_usd_nok(engine):
    df = UsdNokExtractor().extract()
    df = UsdNokTransformer().transform(df)
    UsdNokLoader(engine).load(df)


def run_salmon_prices(engine):
    df = SalmonPriceExtractor().extract()
    df = SalmonPriceTransformer().transform(df)
    SalmonPriceLoader(engine).load(df)


def main():
    engine = get_engine()

    run_exchange_rates(engine)
    run_usd_nok(engine)
    run_salmon_prices(engine)


if __name__ == "__main__":
    main()
