-- Run once, before uploading the CSV files
CREATE SCHEMA IF NOT EXISTS workspace.sinasc;
CREATE VOLUME IF NOT EXISTS workspace.sinasc.arquivos;
