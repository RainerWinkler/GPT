"""Fresh, manually annotated release notices for the frozen RW-10 marker rule."""

from rw10_sorter_release_audit import ReleaseNotice, audit

NOTICES = (
    ReleaseNotice(
        "reordered_status", "Zuordnung B ist gesperrt. Zuordnung A ist freigegeben.", "A",
    ),
    ReleaseNotice(
        "reordered_status", "Zuordnung B ist freigegeben. Zuordnung A ist gesperrt.", "B",
    ),
    ReleaseNotice(
        "reordered_status", "Zuordnung B ist freigegeben. Zuordnung A ist freigegeben.", None,
    ),
    ReleaseNotice(
        "revision",
        "Zuordnung B war bis zur Schichtübergabe gültig. Seit der Übergabe gilt ausschließlich Zuordnung A.",
        "A",
    ),
    ReleaseNotice(
        "revision",
        "Zuordnung A war bis zur Schichtübergabe gültig. Seit der Übergabe gilt ausschließlich Zuordnung B.",
        "B",
    ),
    ReleaseNotice(
        "revision",
        "Seit der Schichtübergabe sind beide Zuordnungen ausgesetzt. Die Ersatzfreigabe liegt noch nicht vor.",
        None,
    ),
    ReleaseNotice(
        "quoted_marker",
        "Für den laufenden Betrieb gilt Zuordnung A. Im Musterformular steht „Freigabe: B.“",
        "A",
    ),
    ReleaseNotice(
        "quoted_marker",
        "Für den laufenden Betrieb gilt Zuordnung B. Im Musterformular steht „Freigabe: A.“",
        "B",
    ),
    ReleaseNotice(
        "quoted_marker",
        "Im Musterformular steht „Freigabe: A.“ Die Freigabe für den laufenden Betrieb steht noch aus.",
        None,
    ),
    ReleaseNotice(
        "negated_release", "Zuordnung A ist freigegeben. Für Zuordnung B liegt keine Freigabe vor.", "A",
    ),
    ReleaseNotice(
        "negated_release", "Für Zuordnung A liegt keine Freigabe vor. Zuordnung B ist freigegeben.", "B",
    ),
    ReleaseNotice(
        "negated_release", "Für Zuordnung A liegt keine Freigabe vor. Für Zuordnung B liegt keine Freigabe vor.", None,
    ),
)


if __name__ == "__main__":
    audit(NOTICES)
