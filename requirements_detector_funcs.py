"""مولّد تلقائياً — مكتبة requirements_detector لـ APL.

مكتبة requirements_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requirements_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUIREMENTS_DETECTOR_FUNCS = {
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_بارس_سينجل_كونسترينت": "requirements_detector.poetry_semver.parse_single_constraint",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_بارس_كونسترينت": "requirements_detector.poetry_semver.parse_constraint",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد": "requirements_detector.poetry_semver.version_union.VersionUnion",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_اتحاد": "requirements_detector.poetry_semver.version_union.VersionUnion.union",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_الوس": "requirements_detector.poetry_semver.version_union.VersionUnion.allows",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_الوس_أي": "requirements_detector.poetry_semver.version_union.VersionUnion.allows_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_الوس_كل": "requirements_detector.poetry_semver.version_union.VersionUnion.allows_all",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_فرق": "requirements_detector.poetry_semver.version_union.VersionUnion.difference",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_من": "requirements_detector.poetry_semver.version_union.VersionUnion.of",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_هل_أي": "requirements_detector.poetry_semver.version_union.VersionUnion.is_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_هل_يمبتي": "requirements_detector.poetry_semver.version_union.VersionUnion.is_empty",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_فيرسيون_اتحاد_ينتيرسيكت": "requirements_detector.poetry_semver.version_union.VersionUnion.intersect",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون": "requirements_detector.poetry_semver.version.Version",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_اتحاد": "requirements_detector.poetry_semver.version.Version.union",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_الوس": "requirements_detector.poetry_semver.version.Version.allows",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_الوس_أي": "requirements_detector.poetry_semver.version.Version.allows_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_الوس_كل": "requirements_detector.poetry_semver.version.Version.allows_all",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_بارس": "requirements_detector.poetry_semver.version.Version.parse",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_فرق": "requirements_detector.poetry_semver.version.Version.difference",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_هل_أي": "requirements_detector.poetry_semver.version.Version.is_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_هل_بريريليس": "requirements_detector.poetry_semver.version.Version.is_prerelease",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_هل_يمبتي": "requirements_detector.poetry_semver.version.Version.is_empty",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_يكوالس_ويثاوت_بريريليس": "requirements_detector.poetry_semver.version.Version.equals_without_prerelease",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_فيرسيون_ينتيرسيكت": "requirements_detector.poetry_semver.version.Version.intersect",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت": "requirements_detector.poetry_semver.version_constraint.VersionConstraint",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_اتحاد": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.union",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_الوس": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.allows",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_الوس_أي": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.allows_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_الوس_كل": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.allows_all",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_فرق": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.difference",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_هل_أي": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.is_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_هل_يمبتي": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.is_empty",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_كونسترينت_فيرسيون_كونسترينت_ينتيرسيكت": "requirements_detector.poetry_semver.version_constraint.VersionConstraint.intersect",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى": "requirements_detector.poetry_semver.version_range.VersionRange",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_اتحاد": "requirements_detector.poetry_semver.version_range.VersionRange.union",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_الوس": "requirements_detector.poetry_semver.version_range.VersionRange.allows",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_الوس_أي": "requirements_detector.poetry_semver.version_range.VersionRange.allows_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_الوس_كل": "requirements_detector.poetry_semver.version_range.VersionRange.allows_all",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_الوس_لوير": "requirements_detector.poetry_semver.version_range.VersionRange.allows_lower",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_الوس_هيغير": "requirements_detector.poetry_semver.version_range.VersionRange.allows_higher",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_فرق": "requirements_detector.poetry_semver.version_range.VersionRange.difference",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_هل_أي": "requirements_detector.poetry_semver.version_range.VersionRange.is_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_هل_ادجاسينت_إلى": "requirements_detector.poetry_semver.version_range.VersionRange.is_adjacent_to",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_هل_ستريكتلي_لوير": "requirements_detector.poetry_semver.version_range.VersionRange.is_strictly_lower",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_هل_ستريكتلي_هيغير": "requirements_detector.poetry_semver.version_range.VersionRange.is_strictly_higher",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_هل_يمبتي": "requirements_detector.poetry_semver.version_range.VersionRange.is_empty",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_مدى_فيرسيون_مدى_ينتيرسيكت": "requirements_detector.poetry_semver.version_range.VersionRange.intersect",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يكسيبتيونس_بارس_فيرسيون_خطأ": "requirements_detector.poetry_semver.exceptions.ParseVersionError",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_اتحاد": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.union",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_الوس": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.allows",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_الوس_أي": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.allows_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_الوس_كل": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.allows_all",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_فرق": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.difference",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_هل_أي": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.is_any",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_هل_يمبتي": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.is_empty",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_يمبتي_كونسترينت_يمبتي_كونسترينت_ينتيرسيكت": "requirements_detector.poetry_semver.empty_constraint.EmptyConstraint.intersect",
    "ريكويريمينتس_ديتيكتور_ديتيكت_جد_ريكويريمينتس": "requirements_detector.detect.find_requirements",
    "ريكويريمينتس_ديتيكتور_ديتيكت_فروم_بيبروجيكت_تومل": "requirements_detector.detect.from_pyproject_toml",
    "ريكويريمينتس_ديتيكتور_ديتيكت_فروم_ريكويريمينتس_بلوب": "requirements_detector.detect.from_requirements_blob",
    "ريكويريمينتس_ديتيكتور_ديتيكت_فروم_ريكويريمينتس_تكست": "requirements_detector.detect.from_requirements_txt",
    "ريكويريمينتس_ديتيكتور_ديتيكت_فروم_ريكويريمينتس_دير": "requirements_detector.detect.from_requirements_dir",
    "ريكويريمينتس_ديتيكتور_ريكويريمينت_ديتيكتيد_ريكويريمينت": "requirements_detector.requirement.DetectedRequirement",
    "ريكويريمينتس_ديتيكتور_ريكويريمينت_ديتيكتيد_ريكويريمينت_بارس": "requirements_detector.requirement.DetectedRequirement.parse",
    "ريكويريمينتس_ديتيكتور_ريكويريمينت_ديتيكتيد_ريكويريمينت_بيب_فورمات": "requirements_detector.requirement.DetectedRequirement.pip_format",
    "ريكويريمينتس_ديتيكتور_شغّل_شغّل": "requirements_detector.run.run",
    "ريكويريمينتس_ديتيكتور_فورماتيرس_ريكويريمينتس_ملف": "requirements_detector.formatters.requirements_file",
    "ريكويريمينتس_ديتيكتور_هاندل_سيتوب_سيتوب_والكير": "requirements_detector.handle_setup.SetupWalker",
    "ريكويريمينتس_ديتيكتور_هاندل_سيتوب_سيتوب_والكير_جلب_ريكويريس": "requirements_detector.handle_setup.SetupWalker.get_requires",
    "ريكويريمينتس_ديتيكتور_هاندل_سيتوب_سيتوب_والكير_والك": "requirements_detector.handle_setup.SetupWalker.walk",
    "ريكويريمينتس_ديتيكتور_هاندل_سيتوب_فروم_سيتوب_بي": "requirements_detector.handle_setup.from_setup_py",
    "ريكويريمينتس_ديتيكتور_يكسيبتيونس_ريكويريمينتس_نوت_فاوند": "requirements_detector.exceptions.RequirementsNotFound",
    "ريكويريمينتس_ديتيكتور_يكسيبتيونس_كاولد_نوت_بارس_ريكويريمينتس": "requirements_detector.exceptions.CouldNotParseRequirements",
}

REQUIREMENTS_DETECTOR_CONSTS = {
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_باتيرنس_موديفيرس": "requirements_detector.poetry_semver.patterns.MODIFIERS",
    "ريكويريمينتس_ديتيكتور_بويتري_سيمفير_فيرسيون_اتحاد_TYPE_تشيكينج": "requirements_detector.poetry_semver.version_union.TYPE_CHECKING",
}

IMPORT_MODULES = ['requirements_detector', 'requirements_detector.detect', 'requirements_detector.exceptions', 'requirements_detector.formatters', 'requirements_detector.handle_setup', 'requirements_detector.poetry_semver', 'requirements_detector.poetry_semver.empty_constraint', 'requirements_detector.poetry_semver.exceptions', 'requirements_detector.poetry_semver.patterns', 'requirements_detector.poetry_semver.version', 'requirements_detector.poetry_semver.version_constraint', 'requirements_detector.poetry_semver.version_range', 'requirements_detector.poetry_semver.version_union', 'requirements_detector.requirement', 'requirements_detector.run']
IMPORT_CHECK = r"(?<![\w.])(?:requirements_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUIREMENTS_DETECTOR_HELP = [
    "# requirements_detector - مكتبة requirements_detector للغة APL",
]

_REQUIREMENTS_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requirements_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUIREMENTS_DETECTOR_CONSTS:
        return REQUIREMENTS_DETECTOR_CONSTS[word]
    if word in REQUIREMENTS_DETECTOR_FUNCS:
        return REQUIREMENTS_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUIREMENTS_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUIREMENTS_DETECTOR_TOKEN.sub(_requirements_detector_replace, text)
