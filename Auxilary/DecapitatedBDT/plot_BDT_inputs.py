#!/usr/bin/env python3
"""Plot normalized signal and background distributions from a TMVA ROOT file."""

import argparse
import re
from pathlib import Path

import ROOT


DEFAULT_INPUT = (
    "TMVAC_MX1600_MY300_1p1_2022_2022EE_2023_2023BPix_2024_merged_discrete.root"
)


def parse_args():
    parser = argparse.ArgumentParser(
        description=(
            "Discover TMVA input variables and plot normalized signal and "
            "background distributions for each one."
        )
    )
    parser.add_argument(
        "input_file",
        nargs="?",
        default=DEFAULT_INPUT,
        help=f"TMVA ROOT file (default: {DEFAULT_INPUT})",
    )
    parser.add_argument(
        "name_tag",
        nargs="?",
        default="input",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        default="input_variable_plots",
        help="Directory for output plots (default: input_variable_plots)",
    )
    parser.add_argument(
        "--formats",
        nargs="+",
        default=["png", "pdf"],
        help="Output formats, for example: --formats png pdf (default: png pdf)",
    )
    parser.add_argument(
        "--no-normalize",
        action="store_true",
        help="Plot weighted event yields instead of unit-normalized distributions",
    )
    return parser.parse_args()


def find_input_variables_directory(root_file):
    """Return the first InputVariables_Id directory found in a top-level dataset."""
    for key in root_file.GetListOfKeys():
        if not key.GetClassName().startswith("TDirectory"):
            continue
        dataset_dir = key.ReadObj()
        variables_dir = dataset_dir.Get("InputVariables_Id")
        if variables_dir:
            return variables_dir
    raise RuntimeError("No TMVA InputVariables_Id directory was found")


def discover_variables(variables_dir):
    """Find variables having both Signal and Background histograms."""
    signal_suffix = "__Signal_Id"
    background_suffix = "__Background_Id"
    names = {key.GetName() for key in variables_dir.GetListOfKeys()}
    return sorted(
        name[: -len(signal_suffix)]
        for name in names
        if name.endswith(signal_suffix)
        and f"{name[: -len(signal_suffix)]}{background_suffix}" in names
    )


def safe_filename(name):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)


def plot_variable(variables_dir, variable, output_dir, formats, normalize=True, name_tag = "input"):
    signal = variables_dir.Get(f"{variable}__Signal_Id").Clone(f"{variable}_signal")
    background = variables_dir.Get(f"{variable}__Background_Id").Clone(
        f"{variable}_background"
    )
    signal.SetDirectory(0)
    background.SetDirectory(0)

    if normalize:
        if signal.Integral() != 0:
            signal.Scale(1.0 / signal.Integral())
        if background.Integral() != 0:
            background.Scale(1.0 / background.Integral())

    signal.SetLineColor(ROOT.kBlue + 1)
    signal.SetFillColorAlpha(ROOT.kBlue, 0.20)
    signal.SetLineWidth(3)
    background.SetLineColor(ROOT.kRed + 1)
    background.SetFillColorAlpha(ROOT.kRed, 0.20)
    background.SetLineWidth(3)

    canvas = ROOT.TCanvas(f"canvas_{variable}", "", 800, 700)
    canvas.SetLeftMargin(0.13)
    canvas.SetBottomMargin(0.12)
    canvas.SetTicks(1, 1)

    signal.SetMaximum(1.25 * max(signal.GetMaximum(), background.GetMaximum()))
    signal.SetMinimum(0.0)
    y_title = "Normalized events" if normalize else "Weighted events"
    signal.SetTitle(f"{variable};{variable};{y_title}")
    signal.Draw("HIST")
    background.Draw("HIST SAME")

    legend = ROOT.TLegend(0.65, 0.76, 0.88, 0.88)
    legend.SetBorderSize(0)
    legend.SetFillStyle(0)
    legend.AddEntry(signal, "Signal", "lf")
    legend.AddEntry(background, "Background", "lf")
    legend.Draw()

    canvas.RedrawAxis()
    stem = name_tag + "_" + safe_filename(variable)
    for extension in formats:
        canvas.SaveAs(str(output_dir / f"{stem}.{extension.lstrip('.')}"))


def main():
    args = parse_args()
    input_path = Path(args.input_file)
    output_dir = Path(args.output_dir)

    if not input_path.is_file():
        raise FileNotFoundError(f"Input file does not exist: {input_path}")
    output_dir.mkdir(parents=True, exist_ok=True)

    ROOT.gROOT.SetBatch(True)
    ROOT.gStyle.SetOptStat(0)

    root_file = ROOT.TFile.Open(str(input_path), "READ")
    if not root_file or root_file.IsZombie():
        raise RuntimeError(f"Could not open ROOT file: {input_path}")

    try:
        variables_dir = find_input_variables_directory(root_file)
        variables = discover_variables(variables_dir)
        if not variables:
            raise RuntimeError("No matching signal/background input histograms were found")

        print(f"Found {len(variables)} input variables:")
        for variable in variables:
            print(f"  {variable}")
            plot_variable(
                variables_dir,
                variable,
                output_dir,
                args.formats,
                normalize=not args.no_normalize,
                name_tag = args.name_tag
            )
    finally:
        root_file.Close()

    print(f"Plots written to: {output_dir.resolve()}")


if __name__ == "__main__":
    main()
