"""
Title: main.py
Created: 03 June 2025
Author: George Clayton Bennett

Purpose:
Import data from X-Lims, then export aggregated CSV files and PNG plots.
Sanitize Data
Plot data
Export sanitized data to
"""

from .lib.data.exporter import export_sanitized
from .lib.data.importer import import_csv_to_pd_df
from .lib.data.sanitizer import (
    check_for_diversity_in_parameter_units_dictionary,
    compare_columns,
    convert_xlims_data_to_columns,
)
from .lib.environment.bootstrap import ENV_PATH, ENV_TEMPLATE_PATH, ROOT_DIR, initialize_env_file
from .lib.environment.context import IMPORT_DIR
from .lib.environment.env_backup import backup_env_file
from .lib.helpers.helpers import (
    convert_csv_import_filepath_to_csv_export_filepath,
    convert_csv_import_path_to_png_export_path,
    convert_filename_to_title,
    get_csv_filepaths_in_imports,
)
from .lib.plotting.plotter import plot_sanitized


def main():
    initialize_env_file(ENV_PATH, ENV_TEMPLATE_PATH)
    import_csv_list = get_csv_filepaths_in_imports()
    len_import_csv_list = len(import_csv_list)
    print(f"csv file count = {len_import_csv_list} in {IMPORT_DIR}")
    if len_import_csv_list == 0:
        return

    # Import data from xlims export files (manually prepared)
    parameter_units_dictionary_aggregate = {}
    for csv_filepath in import_csv_list:
        print(f"csv_filepath = {csv_filepath.name}")
        df_xlims_i = import_csv_to_pd_df(csv_filepath=csv_filepath)
        # print(f"df_xlims_i = {df_xlims_i}")
        compare_columns(df=df_xlims_i, columnA="SWPPRCalc", columnB="ReportedResult")
        # Sanitize data, convert to unique columns
        parameter_units_dictionary_i = None
        df_sanitized_i, parameter_units_dictionary_i = convert_xlims_data_to_columns(df_xlims_i)
        parameter_units_dictionary_aggregate = check_for_diversity_in_parameter_units_dictionary(
            parameter_units_dictionary_aggregate, parameter_units_dictionary_i
        )
        if df_sanitized_i is not None:
            export_sanitized(
                df=df_sanitized_i,
                csv_export_filepath=convert_csv_import_filepath_to_csv_export_filepath(
                    csv_filepath
                ),
            )
            plot_sanitized(
                df=df_sanitized_i,
                tag=convert_filename_to_title(csv_filepath),
                units=parameter_units_dictionary_i,
                png_filepath=convert_csv_import_path_to_png_export_path(csv_filepath),
            )
    backup_env_file()


if __name__ == "__main__":
    main()
