from dataclasses import dataclass
from datetime import datetime


class MetricV1:
    def __init__(self, alias, field):
        self.alias = alias
        self.field = field


class MetricV2:
    def __init__(self, alias, field):
        self.alias = alias
        self.field = field

    def __repr__(self):
        return f"{self.__class__.__name__}(alias='{self.alias}', field='{self.field}')"


@dataclass
class MetricV3:
    alias: str
    field: str


@dataclass
class MetricV4:
    alias: str
    field: str
    translation: str = "Metrika"


@dataclass
class MetricV5:
    alias: str
    field: str
    product = "Data Analysis"


@dataclass
class MetricV6:
    alias: str
    field: str

    def __post_init__(self):
        self.datetime_create = datetime.now()


@dataclass
class MetricV7:
    alias: str
    field: str

    def __truediv__(self, other):
        return MetricV7(
            alias=f"{self.alias}_/_{other.alias}",
            field=f"({self.field}) / ({other.field})",
        )


@dataclass
class MetricV8:
    alias: str
    field: str

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return self.__class__(
                alias=f"{self.alias}_/_{other}", field=f"({self.field} / {other})"
            )
        if isinstance(other, self.__class__):
            return self.__class__(
                alias=f"{self.alias}_/_{other.alias}",
                field=f"({self.field}) / ({other.field})",
            )
        return NotImplemented


@dataclass
class MetricV9:
    alias: str
    field: str

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return self.__class__(
                alias=f"{self.alias}_/_{other}", field=f"({self.field} / {other})"
            )
        if isinstance(other, self.__class__):
            return self.__class__(
                alias=f"{self.alias}_/_{other.alias}",
                field=f"({self.field}) / ({other.field})",
            )
        return NotImplemented

    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            return self.__class__(
                alias=f"{other}_/_{self.alias}", field=f"({other} / {self.field})"
            )
        return NotImplemented


@dataclass
class MetricV10:
    alias: str
    field: str

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return self.__class__(
                alias=f"{self.alias}_/_{other}", field=f"({self.field} / {other})"
            )
        if isinstance(other, self.__class__):
            return self.__class__(
                alias=f"{self.alias}_/_{other.alias}",
                field=f"({self.field}) / ({other.field})",
            )
        return NotImplemented

    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            return self.__class__(
                alias=f"{other}_/_{self.alias}", field=f"({other} / {self.field})"
            )
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return self.__class__(
                alias=f"{self.alias}_*_{other}", field=f"({self.field} * {other})"
            )
        if isinstance(other, self.__class__):
            return self.__class__(
                alias=f"{self.alias}_*_{other.alias}",
                field=f"{self.field} * {other.field}",
            )
        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)


print("Printing!")
print("MetricV1:\n", MetricV1(alias="Revenue", field="SUM(revenue)"))
print("MetricV2:\n", MetricV2(alias="Revenue", field="SUM(revenue)"))
print("MetricV3:\n", MetricV3(alias="Revenue", field="SUM(revenue)"))
print(
    "MetricV4 with a default value:\n", MetricV4(alias="Revenue", field="SUM(revenue)")
)
print(
    "MetricV4:\n",
    MetricV4(alias="Revenue", field="SUM(revenue)", translation="Pajamos"),
)
print("MetricV5:\n", MetricV5(alias="Revenue", field="SUM(revenue)"))
print(
    "MetricV5 class variable:\n",
    MetricV5(alias="Revenue", field="SUM(revenue)").product,
)

MetricRevenue = MetricV6(alias="Revenue", field="SUM(revenue)")
print("MetricV6 datetime_crate from post_init:\n", MetricRevenue.datetime_create)

MetricRevenue = MetricV7(alias="Revenue", field="SUM(revenue)")
MetricSessions = MetricV7(alias="Sessions", field="SUM(sessions)")
print("MetricRevenue / MetricSessions:\n", MetricRevenue / MetricSessions)
print(
    "MetricRevenue.__truediv__(MetricSessions):\n",
    MetricRevenue.__truediv__(MetricSessions),
)

MetricSearches = MetricV7(alias="Searches", field="SUM(searches)")
print("MetricRevenue / MetricSearches:\n", MetricRevenue / MetricSearches)

print(
    "MetricV8(alias='Revenue', field='SUM(revenue)') / 1000000 / 1000 / 300:\n",
    MetricV8(alias="Revenue", field="SUM(revenue)") / 1000000 / 1000 / 300,
)

print(
    "10000 / MetricV9(alias='Revenue', field='SUM(revenue)'):\n",
    10000 / MetricV9(alias="Revenue", field="SUM(revenue)"),
)

MetricRevenue = MetricV9(alias="Revenue", field="SUM(revenue)")
print("MetricRevenue.__rtruediv__(3.14):\n", MetricRevenue.__rtruediv__(3.14))

MetricRevenue = MetricV10(alias="Revenue", field="SUM(revenue)")
MetricSessions = MetricV10(alias="Sessions", field="SUM(sessions)")
MetricSearches = MetricV10(alias="Searches", field="SUM(searches)")
MetricRevenuePerSessions = MetricRevenue / MetricSessions
print("MetricRevenuePerSessions:\n", MetricRevenuePerSessions)

MetricRpm = MetricRevenue / MetricSearches * 1000
print("MetricRpm:\n", MetricRpm)

MetricSessionsBounced = MetricV10(
    alias="SessionsBounced", field="SUM(CASE WHEN views=1 THEN sessions ELSE 0 END)"
)
MetricSessionsBouncedPercent = MetricSessionsBounced / MetricSessions * 100
print("MetricSessionsBouncedPercent:\n", MetricSessionsBouncedPercent)
