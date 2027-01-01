import argparse

def main(**kwargs):
    kwargs.setdefault("run_only_yaml", not kwargs.get("filter"))
    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs["run_action"] = True
    #kwargs["run_action"] = False

    kwargs["run_scad"] = True

    kwargs["generate_stl"] = True

    import working
    working.run(**kwargs)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Regenerate the hardware catalogue")
    parser.add_argument("--filter", help="Select part IDs with a shell-style glob")
    parser.add_argument("--geometry-only", action="store_true", help="Generate meshes and drawings without Blender")
    parser.add_argument("--jobs", dest="model_jobs", type=int, default=1, help="Concurrent 3D workers")
    parser.add_argument("--force", action="store_true", help="Rebuild selected 3D assets including PNGs")
    parser.add_argument("--only-yaml", dest="run_only_yaml", action=argparse.BooleanOptionalAction,
                        default=None, help="Refresh the complete sibling YAML and thumbnail export")
    options = vars(parser.parse_args())
    if options["run_only_yaml"] is None:
        options.pop("run_only_yaml")
    main(**options)
