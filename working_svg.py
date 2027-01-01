"""Source-catalogue SVG drawing stage; recipes are populated with OOMP parts."""
import working_svg_computer
import working_svg_screw_diagrams


def main(**kwargs):
    result = working_svg_screw_diagrams.main(**kwargs)
    working_svg_computer.main(**kwargs)
    return result

if __name__ == '__main__':
    main()
