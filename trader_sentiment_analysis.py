Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:/Users/sandh/AppData/Local/Programs/Python/Python314/internship.py
Traceback (most recent call last):
  File "C:/Users/sandh/AppData/Local/Programs/Python/Python314/internship.py", line 4, in <module>
    sentiment = pd.read_csv("fear_greed_index.csv")
  File "C:\Users\sandh\AppData\Local\Programs\Python\Python314\Lib\site-packages\pandas\io\parsers\readers.py", line 873, in read_csv
    return _read(filepath_or_buffer, kwds)
  File "C:\Users\sandh\AppData\Local\Programs\Python\Python314\Lib\site-packages\pandas\io\parsers\readers.py", line 300, in _read
    parser = TextFileReader(filepath_or_buffer, **kwds)
  File "C:\Users\sandh\AppData\Local\Programs\Python\Python314\Lib\site-packages\pandas\io\parsers\readers.py", line 1645, in __init__
    self._engine = self._make_engine(f, self.engine)
  File "C:\Users\sandh\AppData\Local\Programs\Python\Python314\Lib\site-packages\pandas\io\parsers\readers.py", line 1904, in _make_engine
    self.handles = get_handle(
  File "C:\Users\sandh\AppData\Local\Programs\Python\Python314\Lib\site-packages\pandas\io\common.py", line 930, in get_handle
    handle = open(
FileNotFoundError: [Errno 2] No such file or directory: 'fear_greed_index.csv'

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
============================================================
SENTIMENT DATA
============================================================
Shape: (2644, 4)

Columns
Index(['timestamp', 'value', 'classification', 'date'], dtype='str')

Missing Values
timestamp         0
value             0
classification    0
date              0
dtype: int64

Duplicate Rows
0

First 5 Rows
    timestamp  value classification        date
0  1517463000     30           Fear  2018-02-01
1  1517549400     15   Extreme Fear  2018-02-02
2  1517635800     40           Fear  2018-02-03
3  1517722200     24   Extreme Fear  2018-02-04
4  1517808600     11   Extreme Fear  2018-02-05



============================================================
TRADER DATA
============================================================
Shape: (211224, 16)

Columns
Index(['Account', 'Coin', 'Execution Price', 'Size Tokens', 'Size USD', 'Side',
       'Timestamp IST', 'Start Position', 'Direction', 'Closed PnL',
       'Transaction Hash', 'Order ID', 'Crossed', 'Fee', 'Trade ID',
       'Timestamp'],
      dtype='str')

Missing Values
Account             0
Coin                0
Execution Price     0
Size Tokens         0
Size USD            0
Side                0
Timestamp IST       0
Start Position      0
Direction           0
Closed PnL          0
Transaction Hash    0
Order ID            0
Crossed             0
Fee                 0
Trade ID            0
Timestamp           0
dtype: int64

Duplicate Rows
0

First 5 Rows
                                      Account  Coin  ...      Trade ID     Timestamp
0  0xae5eacaf9c6b9111fd53034a602c192a04e082ed  @107  ...  8.950000e+14  1.730000e+12
1  0xae5eacaf9c6b9111fd53034a602c192a04e082ed  @107  ...  4.430000e+14  1.730000e+12
2  0xae5eacaf9c6b9111fd53034a602c192a04e082ed  @107  ...  6.600000e+14  1.730000e+12
3  0xae5eacaf9c6b9111fd53034a602c192a04e082ed  @107  ...  1.080000e+15  1.730000e+12
4  0xae5eacaf9c6b9111fd53034a602c192a04e082ed  @107  ...  1.050000e+15  1.730000e+12

[5 rows x 16 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===


============================================================
DATE CONVERSION
============================================================
Traceback (most recent call last):
  File "C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py", line 7, in <module>
    sentiment["date"] = pd.to_datetime(sentiment["date"])
NameError: name 'pd' is not defined. Did you mean: 'id'?

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]

=== RESTART: C:/Users/sandh/OneDrive/Desktop/python_internship/internship.py ===
Sentiment Shape: (2644, 4)
Trader Shape: (211224, 16)


============================================================
DATE CONVERSION
============================================================
   Trade_Date classification
0  2018-02-01           Fear
1  2018-02-02   Extreme Fear
2  2018-02-03           Fear
3  2018-02-04   Extreme Fear
4  2018-02-05   Extreme Fear

   Trade_Date  Closed PnL
0  2024-10-27         0.0
1  2024-10-27         0.0
2  2024-10-27         0.0
3  2024-10-27         0.0
4  2024-10-27         0.0

============================================================
DATE RANGE CHECK
============================================================
Sentiment Date Range:
2018-02-01 to 2025-05-02

Trader Date Range:
2023-03-28 to 2025-06-15

============================================================
MERGING DATASETS
============================================================
Merged Shape: (211224, 18)

First 5 Rows:
   Trade_Date classification  Closed PnL
0  2024-10-27          Greed         0.0
1  2024-10-27          Greed         0.0
2  2024-10-27          Greed         0.0
3  2024-10-27          Greed         0.0
4  2024-10-27          Greed         0.0

Missing Sentiment Values After Merge:
26961

============================================================
KPI CALCULATIONS
============================================================

Daily PnL
   Trade_Date    Closed PnL
0  2023-03-28  0.000000e+00
1  2023-11-14  1.555034e+02
2  2024-03-09  1.769655e+05
3  2024-07-03  1.587424e+05
4  2024-10-27  3.189461e+06

Daily Trade Count
   Trade_Date  Trade_Count
0  2023-03-28            3
1  2023-11-14         1045
2  2024-03-09         6962
3  2024-07-03         7141
4  2024-10-27        35241

Average Trade Size
   Trade_Date      Size USD
0  2023-03-28    159.000000
1  2023-11-14  11057.827522
2  2024-03-09   5660.265764
3  2024-07-03   3058.848110
4  2024-10-27   2949.625864

Win Rate (%)
   Trade_Date        Win
0  2023-03-28   0.000000
1  2023-11-14  27.464115
2  2024-03-09  49.008905
3  2024-07-03  31.718247
4  2024-10-27  45.160467

Long / Short Table
Side          BUY   SELL
Trade_Date              
2023-03-28      3      0
2023-11-14    491    554
2024-03-09   3371   3591
2024-07-03   3505   3636
2024-10-27  14927  20314

============================================================
FEAR vs GREED ANALYSIS
============================================================
                Average_PnL     Total_PnL  ...  Number_of_Trades   Win_Rate
classification                             ...                             
Extreme Greed     25.418772  1.769655e+05  ...              6962  49.008905
Fear              50.047622  6.699925e+06  ...            133871  41.514592
Greed             87.894859  3.189617e+06  ...             36289  44.647138
Neutral           22.229713  1.587424e+05  ...              7141  31.718247

[4 rows x 5 columns]
