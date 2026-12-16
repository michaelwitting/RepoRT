## ---------------------------
##
## Script name: metadata_standardize.R
##
## Purpose of script: Standardization of meta data
##
## Author: Dr. Michael Witting
##
## Date Created: 2020-06-19
##
## Copyright (c) Michael Witting, 2020
## Email: michael.witting@helmholtz-muenchen.de
##
## -----------------------------------------------------------------------------
##
## Notes:
##
## This script performs the standardization of the separation metadata
##
## -----------------------------------------------------------------------------

# ==============================================================================
# load required libraries
# ==============================================================================
library(tidyverse)
source("scripts/R_ci/helper_functions.R")

# ==============================================================================
# read the data and create tibble for data analysis
# ==============================================================================
# folders from command arguments -----------------------------------------------
data_folders <- file.path('raw_data', commandArgs(trailingOnly=TRUE))

# read data  and perform standardization ----------------------------------------
for(data_folder in data_folders) {

  cat(paste(Sys.time(), "processing", data_folder, "\n"))

  # ============================================================================
  # convert between TSV and YAML metadata formats (before standardization)
  # ============================================================================
  system(paste("python3 scripts/Python/convert_metadata.py", basename(data_folder)))

  # ============================================================================
  # read and standardize meta data
  # ============================================================================
  meta_data_file <- list.files(data_folder,
                               pattern = "_metadata.tsv$",
                               full.names = TRUE)

  if(length(meta_data_file) > 0 && file.exists(meta_data_file)) {

    meta_data <- read_tsv(meta_data_file, show_col_types = FALSE)

    # calculate additional parameters (a column.t0 given in the raw metadata is kept)
    t0 <- ((0.5 * meta_data$column.length * meta_data$column.id ^ 2) / 1000) / meta_data$column.flowrate

    if("column.t0" %in% colnames(meta_data) && isTRUE(meta_data$column.t0 > 0)) {

      # keep the given t0

    } else if(!is.na(t0)) {

      meta_data$column.t0 <- t0

    } else {

      meta_data$column.t0 <- 0

    }

    # ============================================================================
    # write results
    # ============================================================================
    # create new path ------------------------------------------------------------
    result_folder <- paste0("processed_data/", basename(data_folder))

    if(!dir.exists(result_folder)) {
      dir.create(result_folder)
    }

    meta_data <- check_metadata(meta_data)

    write_tsv(meta_data,
              paste0(result_folder,
                     "/",
                     basename(data_folder),
                     "_metadata.tsv"),
              na = "")
  }

  # ============================================================================
  # convert between TSV and YAML metadata formats (after standardization)
  # ============================================================================
  system(paste("python3 scripts/Python/convert_metadata.py", basename(data_folder)))


  # ============================================================================
  # read and standardize gradient data
  # ============================================================================
  gradient_data_file <- list.files(data_folder,
                               pattern = "_gradient.tsv$",
                               full.names = TRUE)

  if(length(gradient_data_file) > 0 && file.exists(gradient_data_file)) {

    gradient_data <- read_tsv(gradient_data_file, show_col_types = FALSE)

    # ============================================================================
    # write results
    # ============================================================================
    # create new path ------------------------------------------------------------
    result_folder <- paste0("processed_data/", basename(data_folder))

    if(!dir.exists(result_folder)) {
      dir.create(result_folder)
    }

    write_tsv(gradient_data,
              paste0(result_folder,
                     "/",
                     basename(data_folder),
                     "_gradient.tsv"),
              na = "")
  }

  # ============================================================================
  # copy "info" file to processed data folder
  # ============================================================================
  info_file <- list.files(data_folder,
                          pattern = "_info.tsv$",
                          full.names = TRUE)

  if(length(info_file) > 0 && file.exists(info_file)) {
    result_folder <- paste0("processed_data/", basename(data_folder))
    file.copy(info_file, paste0(result_folder,
                                "/",
                                basename(data_folder),
                                "_info.tsv"), overwrite = TRUE)
  }
}
