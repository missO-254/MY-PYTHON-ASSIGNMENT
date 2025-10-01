{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9148860c",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "\n",
    "# Load dataset\n",
    "df = pd.read_csv(\"metadata.csv\")\n",
    "\n",
    "# Quick checks\n",
    "print(\"Shape of dataset:\", df.shape)\n",
    "print(df.head(3))\n",
    "print(df.info())\n",
    "print(\"Missing values:\\n\", df.isnull().sum().head())\n",
    "\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ab168494",
   "metadata": {
    "vscode": {
     "languageId": "plaintext"
    }
   },
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
