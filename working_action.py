import copy

import argparse
#process
#  locations set in working_parts.odsis 
#  export to working_parts.csvhe best letrence_ doside of the board
#  run this script

def main(**kwargs):
    import fnmatch
    from pathlib import Path

    from working_label_drawer import render
    from working_metadata import read_yaml, write_text_atomic
    from working_computer_contact_sheet import main as computer_contact_sheet
    from working_navigation_computer import main as computer_navigation

    pattern = kwargs.get("filter") or "*"
    for path in sorted(Path("parts").glob("hardware_screw_wood_mdf_confirmat_*/working.yaml")):
        if fnmatch.fnmatchcase(path.parent.name, pattern):
            from working_navigation_computer import relative_link, write_page
            import shutil
            part = read_yaml(path)
            write_page(path=path.with_name("label_drawer.svg"), content=render(part))
            folder = Path("navigation_oobb").joinpath(*(part[f"taxonomy_{i}"] for i in range(1, 9)))
            target = relative_link(source=folder, target=path.with_name("README.md"))
            write_page(path=folder/"README.md", content=f"# Confirmat screw\n\n[Open part and models]({target})")
            for file in ("working.yaml", "label_drawer.svg", *part["svg_details"]["variants"].values()):
                shutil.copy2(path.with_name(file), folder/file)
    if pattern.startswith("hardware_screw_wood_mdf_confirmat_"):
        return
    for path in sorted(Path("parts").glob("hardware_computer_*/working.yaml")):
        if fnmatch.fnmatchcase(path.parent.name, pattern):
            output = path.with_name("label_drawer.svg")
            label = render(read_yaml(path)).rstrip()+"\n"
            if not output.exists() or output.read_text(encoding="utf-8") != label:
                write_text_atomic(output, label)
    computer_contact_sheet(**kwargs)
    computer_navigation(**kwargs)
    if (kwargs.get("filter") or "").startswith("hardware_computer_"):
        return
    import oomlout_roboclick
    import working_oomp

    #delete options
    run_delete = False
    run_delete = True
    filter_part_name = ""

    #run delete
    if run_delete:
        kwargs2 = copy.deepcopy(kwargs)
        filter_part_name = filter_part_name
        filters_to_run = []
        if True:
            pass
            #filters_to_run.append("all")
            #filters_to_run.append("regenerate_ai")
            filters_to_run.append("regenerate_corel")

        filters_within_directory = {}
        if True:        
            filters_within_directory["regenerate_ai"] = ["initial_generated.png", "initial_generated_trace.png"]
            filters_within_directory["regenerate_corel"] = ["label.png"]
        
        kwargs2["filters_to_run"] = filters_to_run
        kwargs2["filters_within_directory"] = filters_within_directory
        kwargs2["filter_part_name"] = filter_part_name
        import working_delete
        working_delete.main(**kwargs2)

    #run oomp creation
    if True:
        working_oomp.main(**kwargs)

    #run roboclick_ai
    if True:
        directory = "parts"
        kwargs["directory"] = directory
        kwargs["mode"] = "ai"
        oomlout_roboclick.run_folder_recursive(**kwargs)

    #run_roboclick_corel
    if True:
        directory = "parts"
        kwargs["directory"] = directory
        kwargs["mode"] = "corel"
        oomlout_roboclick.run_folder_recursive(**kwargs)

    

if __name__ == '__main__':
    # parse arguments
    argparser = argparse.ArgumentParser(description='project description')
    #--file_input -fi
    argparser.add_argument('--file_input', '-fi', type=str, default='', help='file_input')    
    args = argparser.parse_args()
    kwargs = {}
    # update kwargs with args
    kwargs.update(vars(args))

    
    
    
    
    main(**kwargs)
