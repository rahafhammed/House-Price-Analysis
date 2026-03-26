# 🏠 Hauspreis-Analyse (King County)

Dieses Repository enthält eine explorative Datenanalyse (EDA) der Hausverkaufspreise in King County. Das Projekt wurde mit Python und Pandas realisiert.

## 📊 Datensatz-Struktur
Der Datensatz umfasst **21.613 Zeilen** und **21 Spalten**. Hier ist eine Übersicht der ersten 5 Zeilen:

| id | date | price | bedrooms | bathrooms | sqft_living | floors |
|:---|:---|:---|:---|:---|:---|:---|
| 7129300520 | 20141013T00 | 221900.0 | 3 | 1.00 | 1180 | 1.0 |
| 6414100192 | 20141209T00 | 538000.0 | 3 | 2.25 | 2570 | 2.0 |
| 5631500400 | 20150225T00 | 180000.0 | 2 | 1.00 | 770 | 1.0 |
| 2487200875 | 20141209T00 | 604000.0 | 4 | 3.00 | 1960 | 1.0 |
| 1954400510 | 20150218T00 | 510000.0 | 3 | 2.00 | 1680 | 1.0 |



## 🔍 Daten-Info (Data Cleaning)
Nach der Überprüfung mit `.info()` wurden folgende Erkenntnisse gewonnen:
- **Keine fehlenden Werte:** Alle 21.613 Einträge sind vollständig (Non-null).
- **Datentypen:** Überwiegend numerisch (`int64`, `float64`), das Datum ist als `object` gespeichert.

## 📈 Statistische Zusammenfassung
Die wichtigsten statistischen Kennzahlen der Verkaufsdaten:

| Kennzahl | Price (USD) | Bedrooms | sqft_living | yr_built |
|:---|:---|:---|:---|:---|
| **Mittelwert (Mean)** | 540,088 | 3.37 | 2,079 | 1971 |
| **Minimum** | 75,000 | 0 | 290 | 1900 |
| **Median (50%)** | 450,000 | 3.00 | 1,910 | 1975 |
| **Maximum** | 7,700,000 | 33 | 13,540 | 2015 |

## 🛠️ Verwendete Bibliotheken
* `pandas` für die Datenmanipulation.
* `numpy` für mathematische Operationen.
* `matplotlib` & `seaborn` für die Visualisierung.

---
*Erstellt von [DEIN_NAME]*


### 1. House Price Distribution
- The house prices are **right-skewed**, indicating that most houses are priced between **$300k and $600k**.
- There are several **outliers** with prices exceeding **$4 million**, representing luxury properties.
- The **KDE line** confirms that the data does not follow a perfectly normal distribution.
![Price Distribution](./visuals/price_dist.png)

### 2. Correlation Analysis (Heatmap)
- **Strongest Predictors:** `sqft_living` and `grade` show the highest positive correlation with `price`.
- **Space Matters:** Both `sqft_above` and `sqft_living15` (renovated space) significantly impact the house value.
- **Insights:** Physical size and construction quality are more important to the price than the land size (`sqft_lot`).
![Correlation Heatmap](./visuals/heatmap.png)

### 3. Living Area vs. Price (Scatter Plot)
- **Direct Relationship:** A clear positive trend shows that price increases with square footage.
- **Variability:** Beyond 4,000 sqft, the price variance increases, suggesting other factors like location or luxury features start to dominate.
- **Outliers Identified:** Identified properties with massive square footage but relatively lower prices, which warrant further investigation.

![Scatter Plot](./visuals/scatter_plot.png)

### 4. Price Distribution by Bedrooms (Box Plot)
- **General Trend:** Median prices generally increase with the number of bedrooms up to 8.
- **Data Anomalies:** Identified a house with 33 bedrooms but a relatively low price, which may indicate a data outlier or entry error.
- **Luxury Outliers:** Houses with 5 to 6 bedrooms show the most extreme price outliers, reaching over $7 million.
![Box Plot](./visuals/bedroom_box.png)
