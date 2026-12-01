let
  pkgs = import (builtins.fetchTarball "https://github.com/goromal/anixpkgs/archive/refs/tags/v8.38.11.tar.gz") {};
  py = pkgs.python313; # should match the version used with sage TODO tightly couple these to anix version
in pkgs.mkShell {
  buildInputs = with pkgs; with py.pkgs; [
    sage
    py
    numpy
    opencv4
    scipy
    geometry
    pysignals
    pyceres
    pyceres_factors
    mesh-plotter
    indi-harness
    pymavlink
    find_rotational_conventions
    (octaveFull.withPackages (ps: with ps; [
      control
    ]))
  ];
}

