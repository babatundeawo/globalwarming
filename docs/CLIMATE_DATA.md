# Climate data notes and update policy

**Last reviewed:** 31 December 2026

This project intentionally separates live weather, live feeds, annual observations and partial-year climate updates. A value must always be presented with its unit, period, source and baseline.

## Global indicators shown in the Data Explorer

- **Global temperature:** WMO reports a January–September 2026 global mean anomaly of 1.47 ± 0.13°C relative to 1850–1900, using nine datasets. This is a preliminary nine-month estimate, not a final calendar-year value.
- **Atmospheric CO₂:** WMO reports a 2025 global mean concentration of 426.8 ppm. The historical chart instead uses NOAA's Mauna Loa annual mean series, whose 2025 station mean is 427.35 ppm. These are different spatial measures and should not be treated as interchangeable.
- **Ocean heat:** WMO reports record upper-2,000-metre ocean heat content in 2025; preliminary observations through July 2026 suggest another record.
- **Sea level:** WMO reports a record global mean sea level in 2026 in the satellite altimetry era.
- **Sea ice:** WMO reports a very low Arctic annual maximum and the third-lowest Antarctic annual maximum in the satellite era in 2026.
- **Renewable electricity:** Our World in Data / Ember shows renewable electricity generation shares of 23.8% (2015), 32.0% (2024), and 33.8% (2025). This is electricity generation, not total energy use.

Sources:
- WMO, [State of the Climate 2026](https://wmo.int/media/press-release/state-of-climate-2026-gives-new-meaning-phrase-charts)
- WMO, [State of the Climate Update for COP31](https://public.wmo.int/resources/publication-series/state-of-climate-update-cop/state-of-climate-update-cop31)
- NOAA GML, [Mauna Loa CO₂ trends and downloads](https://gml.noaa.gov/ccgg/trends/data.html)
- NOAA NCEI, [Global Climate at a Glance](https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/global/time-series)
- Our World in Data / Ember, [Renewable electricity share](https://ourworldindata.org/grapher/electricity-mix?frequency=annual&metric=share_of_generation&source=renewables)

## Nigeria observations

The Nigeria Climate Watch page uses selected findings from NiMet's 2025 State of the Climate report:
- Nine of the ten years from 2016–2025 ranked among the 12 warmest in Nigeria's record.
- Daytime temperatures of at least 40°C were recorded in 23 cities in 2025.
- Nguru recorded 100 days above 40°C and a reported maximum of 44.6°C; the report also gives maxima of 44.5°C for Maiduguri and Sokoto and 45.0°C for Yola.
- The report describes 2025 flood events in states including Niger, Kwara, Borno, Ondo and Rivers and prolonged dry spells in parts of Oyo and Kwara.

Sources:
- NiMet, [State of the Climate in Nigeria 2025 (PDF)](https://nimet.gov.ng/downloader?file=admin%2Fuploads%2Fpublications%2F698f49a29a834_State+of+the+Climate+2025.pdf.pdf)
- World Bank, [Climate Change Knowledge Portal: Nigeria](https://climateknowledgeportal.worldbank.org/country/nigeria)

The World Bank's country summary cites an ERA5-based temperature trend of approximately 0.21°C per decade since 1970. This is a specific reanalysis-derived indicator; it should not be presented as an official NiMet station average.

## Country comparisons

The comparisons page uses:
- 2025 territorial fossil-fuel and industrial CO₂ emissions per person: Nigeria 0.60 t, India 2.19 t, world 4.74 t, China 8.77 t, United States 14.50 t.
- 2025 renewable share of electricity: Brazil 86.6%, China 37.0%, world 33.8%, United States 25.6%, India 24.1%.

Sources:
- Our World in Data, [CO₂ emissions per capita](https://ourworldindata.org/grapher/co-emissions-per-capita?country=NGA~IND~CHN~USA~OWID_WRL), Global Carbon Budget 2026.
- Our World in Data, [Renewable electricity share](https://ourworldindata.org/grapher/electricity-mix?frequency=annual&metric=share_of_generation&source=renewables), Ember 2026.

The two indicators have different definitions. Per-capita CO₂ excludes land-use change and is not a personal footprint. Renewable electricity share does not represent renewable energy across transport, heating and industry. Nigeria is not plotted in the renewables chart because the cited comparison did not return a directly comparable 2025 value.

## Maintenance rules

1. Review the data sources annually and whenever a provider publishes a major update.
2. Do not extrapolate an annual record from a partial-year observation.
3. Do not mix temperature baselines (for example, 1850–1900 and 1901–2000) on one axis without explicit conversion.
4. Keep station measurements distinct from global averages.
5. State whether a dataset is observed, reanalysed, projected or estimated.
6. Preserve units, time periods, source links and caveats when updating figures.
7. For Nigeria, prioritise NiMet for national observations and use the World Bank portal for modelled context and risk layers.
