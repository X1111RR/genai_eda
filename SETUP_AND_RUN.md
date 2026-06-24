# Sample Sales Dataset and Automated EDA Setup

Use Python 3.10 for best compatibility.

## Create and Activate a Virtual Environment

Linux/Mac:

```bash
python3.10 -m venv eda_env
source eda_env/bin/activate
```

Windows PowerShell:

```powershell
py -3.10 -m venv eda_env
.\eda_env\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
py -3.10 -m venv eda_env
eda_env\Scripts\activate.bat
```

## Install Libraries

```bash
python -m pip install "pandas>=2.0.0" "numpy>=1.24.0"
```

For automated EDA reports, install these compatible libraries:

```bash
python -m pip install "pandas>=2.0.0,<3.0.0" "ydata-profiling>=4.6.0" "sweetviz>=2.3.0"
```

## Generate the Dataset

```bash
python generate_sales_data.py
```

This creates `sales_data.csv` with 100,000 rows and these columns:

- `transaction_id`
- `customer_id`
- `product`
- `category`
- `quantity`
- `price`
- `revenue`
- `date`
- `region`

The generated data includes 5% missing values in `price` and 2% missing values
in `region`.


## Run Automated EDA

```bash
python automated_eda.py
```

This creates:

- `ydata_report.html`
- `sweetviz_report.html`

## D-Tale Interactive EDA Setup

Use Python 3.10 and run in Spyder IDE for best results.

Create and activate a dedicated D-Tale virtual environment.

Linux/Mac:

```bash
python3.10 -m venv dtale_env
source dtale_env/bin/activate
```

Windows PowerShell:

```powershell
py -3.10 -m venv dtale_env
.\dtale_env\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
py -3.10 -m venv dtale_env
dtale_env\Scripts\activate.bat
```

Install compatible libraries:

```bash
python -m pip install "pandas>=2.0.0" "dtale>=3.10.0"
```

Launch D-Tale:

```bash
python interactive_dtale.py
```

The script loads `sales_data.csv`, opens the D-Tale GUI in your browser, and prints the URL for accessing the interface.

