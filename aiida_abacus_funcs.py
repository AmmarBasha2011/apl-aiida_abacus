"""مولّد تلقائياً — مكتبة aiida_abacus لـ APL.

مكتبة aiida_abacus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiida_abacus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIIDA_ABACUS_FUNCS = {
    "مكتبة_بارسيرس_اباكوس_اباكوس_بارسير": "aiida_abacus.parsers.abacus.AbacusParser",
    "مكتبة_بارسيرس_اباكوس_اباكوس_بارسير_بارس": "aiida_abacus.parsers.abacus.AbacusParser.parse",
    "مكتبة_بارسيرس_اباكوس_اباكوس_بارسير_تشيك_تضمين_نود": "aiida_abacus.parsers.abacus.AbacusParser.check_include_node",
    "مكتبة_بارسيرس_راو_بارسيرس_أساس_راو_بارسير": "aiida_abacus.parsers.raw_parsers.BaseRawParser",
    "مكتبة_بارسيرس_راو_بارسيرس_اباكوس_راو_بارسير": "aiida_abacus.parsers.raw_parsers.AbacusRawParser",
    "مكتبة_بارسيرس_راو_بارسيرس_اباكوس_راو_بارسير_بارس": "aiida_abacus.parsers.raw_parsers.AbacusRawParser.parse",
    "مكتبة_بارسيرس_راو_بارسيرس_اباكوس_راو_بارسير_بارس_بلوكس": "aiida_abacus.parsers.raw_parsers.AbacusRawParser.parse_blocks",
    "مكتبة_بارسيرس_راو_بارسيرس_اباكوس_راو_بارسير_بارس_كبوينتس": "aiida_abacus.parsers.raw_parsers.AbacusRawParser.parse_kpoints",
    "مكتبة_بارسيرس_راو_بارسيرس_اباكوس_راو_بارسير_بارس_يجينفالويس": "aiida_abacus.parsers.raw_parsers.AbacusRawParser.parse_eigenvalues",
    "مكتبة_بارسيرس_راو_بارسيرس_باندس_بارسير": "aiida_abacus.parsers.raw_parsers.BandsParser",
    "مكتبة_بارسيرس_راو_بارسيرس_باندس_بارسير_بارس": "aiida_abacus.parsers.raw_parsers.BandsParser.parse",
    "مكتبة_بارسيرس_راو_بارسيرس_بلوك_بارسير": "aiida_abacus.parsers.raw_parsers.BlockParser",
    "مكتبة_بارسيرس_راو_بارسيرس_بلوك_بارسير_بارس": "aiida_abacus.parsers.raw_parsers.BlockParser.parse",
    "مكتبة_بارسيرس_راو_بارسيرس_بلوك_بارسير_كونفيرت_نوع": "aiida_abacus.parsers.raw_parsers.BlockParser.convert_type",
    "مكتبة_بارسيرس_راو_بارسيرس_سترو_بارسير": "aiida_abacus.parsers.raw_parsers.StruParser",
    "مكتبة_بارسيرس_راو_بارسيرس_سترو_بارسير_بارس": "aiida_abacus.parsers.raw_parsers.StruParser.parse",
    "مكتبة_بارسيرس_راو_بارسيرس_سترو_بارسير_بارس_بلوكس": "aiida_abacus.parsers.raw_parsers.StruParser.parse_blocks",
    "مكتبة_بارسيرس_راو_بارسيرس_سترو_بارسير_بارس_ستروكتور": "aiida_abacus.parsers.raw_parsers.StruParser.parse_structure",
    "مكتبة_بارسيرس_راو_بارسيرس_كبوينتس_بارسير": "aiida_abacus.parsers.raw_parsers.KpointsParser",
    "مكتبة_بارسيرس_راو_بارسيرس_كبوينتس_بارسير_بارس": "aiida_abacus.parsers.raw_parsers.KpointsParser.parse",
    "مكتبة_بارسيرس_راو_بارسيرس_ينتيرنال_باراميتيرس_بارسير": "aiida_abacus.parsers.raw_parsers.InternalParametersParser",
    "مكتبة_بارسيرس_راو_بارسيرس_ينتيرنال_باراميتيرس_بارسير_بارس": "aiida_abacus.parsers.raw_parsers.InternalParametersParser.parse",
    "مكتبة_بيانات_اباكوس_باراميتيرس": "aiida_abacus.data.AbacusParameters",
    "مكتبة_بيانات_اباكوس_باراميتيرس_فاليدات": "aiida_abacus.data.AbacusParameters.validate",
    "مكتبة_بيانات_اباكوس_باراميتيرس_كمدلين_بارامس": "aiida_abacus.data.AbacusParameters.cmdline_params",
    "مكتبة_بيانات_وربيتال_اتوميك_وربيتال_بيانات": "aiida_abacus.data.orbital.AtomicOrbitalData",
    "مكتبة_بيانات_وربيتال_اتوميك_وربيتال_بيانات_جلب_ور_إنشاء": "aiida_abacus.data.orbital.AtomicOrbitalData.get_or_create",
    "مكتبة_بيانات_وربيتال_اتوميك_وربيتال_بيانات_فاليدات_مد_5_وربيتال": "aiida_abacus.data.orbital.AtomicOrbitalData.validate_md5_orbital",
    "مكتبة_بيانات_وربيتال_دوالفيل_ميكسين": "aiida_abacus.data.orbital.DualfileMixin",
    "مكتبة_بيانات_وربيتال_دوالفيل_ميكسين_افتح_ثانية": "aiida_abacus.data.orbital.DualfileMixin.open_second",
    "مكتبة_بيانات_وربيتال_دوالفيل_ميكسين_جلب_كونتينت_ثانية": "aiida_abacus.data.orbital.DualfileMixin.get_content_second",
    "مكتبة_بيانات_وربيتال_دوالفيل_ميكسين_ضبط_ملف_ثانية": "aiida_abacus.data.orbital.DualfileMixin.set_file_second",
    "مكتبة_جمّع_ورب_جمّع_اتوميك_وربيتال_فاميلي": "aiida_abacus.group.orb_group.AtomicOrbitalFamily",
    "مكتبة_جمّع_ورب_جمّع_اتوميك_وربيتال_كوليكتيون": "aiida_abacus.group.orb_group.AtomicOrbitalCollection",
    "مكتبة_جمّع_ورب_جمّع_اتوميك_وربيتال_كوليكتيون_إنشاء_فاميلي": "aiida_abacus.group.orb_group.AtomicOrbitalCollection.create_family",
    "مكتبة_جمّع_ورب_جمّع_اتوميك_وربيتال_كوليكتيون_جلب_وربيتال": "aiida_abacus.group.orb_group.AtomicOrbitalCollection.get_orbital",
    "مكتبة_جمّع_ورب_جمّع_اتوميك_وربيتال_كوليكتيون_يمبورت_وربيتال_ضبط": "aiida_abacus.group.orb_group.AtomicOrbitalCollection.import_orbital_set",
    "مكتبة_جمّع_ورب_جمّع_بارس_ورب_فيلينام": "aiida_abacus.group.orb_group.parse_orb_filename",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون": "aiida_abacus.calculations.AbacusCalculation",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_اكتب_سترو": "aiida_abacus.calculations.AbacusCalculation.write_stru",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_اكتب_كبوينتس": "aiida_abacus.calculations.AbacusCalculation.write_kpoints",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_اكتب_ينبوت": "aiida_abacus.calculations.AbacusCalculation.write_input",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_بريبار_فور_سوبميسيون": "aiida_abacus.calculations.AbacusCalculation.prepare_for_submission",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_جلب_افتراضي_كالك_باثس": "aiida_abacus.calculations.AbacusCalculation.get_default_calc_paths",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_جينيرات_ستروكتور": "aiida_abacus.calculations.AbacusCalculation.generate_structure",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_جينيرات_ينبوت": "aiida_abacus.calculations.AbacusCalculation.generate_input",
    "مكتبة_كالكولاتيونس_اباكوس_كالكولاتيون_ديفين": "aiida_abacus.calculations.AbacusCalculation.define",
    "مكتبة_كومون_بروتوكول_ميكسين": "aiida_abacus.common.ProtocolMixin",
    "مكتبة_كومون_بروتوكول_ميكسين_جلب_افتراضي_بروتوكول": "aiida_abacus.common.ProtocolMixin.get_default_protocol",
    "مكتبة_كومون_بروتوكول_ميكسين_جلب_افيلابل_بروتوكولس": "aiida_abacus.common.ProtocolMixin.get_available_protocols",
    "مكتبة_كومون_بروتوكول_ميكسين_جلب_بروتوكول_فيليباث": "aiida_abacus.common.ProtocolMixin.get_protocol_filepath",
    "مكتبة_كومون_بروتوكول_ميكسين_جلب_بروتوكول_ينبوتس": "aiida_abacus.common.ProtocolMixin.get_protocol_inputs",
    "مكتبة_كومون_بريبار_بروسيس_ينبوتس": "aiida_abacus.common.prepare_process_inputs",
    "مكتبة_كومون_ريكورسيف_ميرج": "aiida_abacus.common.recursive_merge",
    "مكتبة_كومون_ريلاكس_نوع": "aiida_abacus.common.RelaxType",
    "مكتبة_كومون_سبين_نوع": "aiida_abacus.common.SpinType",
    "مكتبة_كومون_كونستانتس": "aiida_abacus.common.CONSTANTS",
    "مكتبة_كومون_ماك_ريتريف_قائمة": "aiida_abacus.common.make_retrieve_list",
    "مكتبة_كومون_وبثولد_باند_خيارات": "aiida_abacus.common.opthold.BandOptions",
    "مكتبة_كومون_وبثولد_خيار_كونتينير": "aiida_abacus.common.opthold.OptionContainer",
    "مكتبة_كومون_وبثولد_خيار_كونتينير_يدا_ديسكريبتيون": "aiida_abacus.common.opthold.OptionContainer.aiida_description",
    "مكتبة_كومون_وبثولد_خيار_كونتينير_يدا_سيرياليز": "aiida_abacus.common.opthold.OptionContainer.aiida_serialize",
    "مكتبة_كومون_وبثولد_خيار_كونتينير_يدا_فاليدات": "aiida_abacus.common.opthold.OptionContainer.aiida_validate",
    "مكتبة_كومون_وبثولد_خيار_كونتينير_يدا_قاموس": "aiida_abacus.common.opthold.OptionContainer.aiida_dict",
    "مكتبة_كومون_وبثولد_سيتينجس_خيارات": "aiida_abacus.common.opthold.SettingsOptions",
    "مكتبة_كومون_وراب_بار_قاموس_ينبوتس": "aiida_abacus.common.wrap_bare_dict_inputs",
    "مكتبة_كومون_يليكترونيك_نوع": "aiida_abacus.common.ElectronicType",
    "مكتبة_هيلبيرس_جلب_كود": "aiida_abacus.helpers.get_code",
    "مكتبة_هيلبيرس_جلب_كومبوتير": "aiida_abacus.helpers.get_computer",
    "مكتبة_هيلبيرس_جلب_مسار_إلى_يكسيكوتابل": "aiida_abacus.helpers.get_path_to_executable",
    "مكتبة_وركفلوس_أساس_إنشاء_كبوينتس_فروم_ديستانك": "aiida_abacus.workflows.base.create_kpoints_from_distance",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة": "aiida_abacus.workflows.base.AbacusBaseWorkChain",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_بريبار_بروسيس": "aiida_abacus.workflows.base.AbacusBaseWorkChain.prepare_process",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_جلب_بروتوكول_فيليباث": "aiida_abacus.workflows.base.AbacusBaseWorkChain.get_protocol_filepath",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_جلب_بويلدير_فروم_بروتوكول": "aiida_abacus.workflows.base.AbacusBaseWorkChain.get_builder_from_protocol",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_ديفين": "aiida_abacus.workflows.base.AbacusBaseWorkChain.define",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_ريبورت_خطأ_هاندليد": "aiida_abacus.workflows.base.AbacusBaseWorkChain.report_error_handled",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_سيتوب": "aiida_abacus.workflows.base.AbacusBaseWorkChain.setup",
    "مكتبة_وركفلوس_أساس_اباكوس_أساس_ورك_سلسلة_فاليدات_كبوينتس": "aiida_abacus.workflows.base.AbacusBaseWorkChain.validate_kpoints",
    "مكتبة_وركفلوس_أساس_تشيك_بسيودو_فاميلي": "aiida_abacus.workflows.base.check_pseudo_family",
    "مكتبة_وركفلوس_أساس_جلب_بسيودوس_كوتوف_فيا_فاميلي": "aiida_abacus.workflows.base.get_pseudos_cutoff_via_family",
    "مكتبة_وركفلوس_باند_أضف_فيرمي_ليفيل": "aiida_abacus.workflows.band.add_fermi_level",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة": "aiida_abacus.workflows.band.AbacusBandWorkChain",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_جلب_بروتوكول_فيليباث": "aiida_abacus.workflows.band.AbacusBandWorkChain.get_protocol_filepath",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_جلب_بويلدير_فروم_بروتوكول": "aiida_abacus.workflows.band.AbacusBandWorkChain.get_builder_from_protocol",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_جينيرات_مسار": "aiida_abacus.workflows.band.AbacusBandWorkChain.generate_path",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_ديفين": "aiida_abacus.workflows.band.AbacusBandWorkChain.define",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_سيتوب": "aiida_abacus.workflows.band.AbacusBandWorkChain.setup",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_شاولد_جينيرات_مسار": "aiida_abacus.workflows.band.AbacusBandWorkChain.should_generate_path",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_شاولد_دو_ريلاكس": "aiida_abacus.workflows.band.AbacusBandWorkChain.should_do_relax",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_شاولد_شغّل_سكف": "aiida_abacus.workflows.band.AbacusBandWorkChain.should_run_scf",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_شغّل_باندس_دوس": "aiida_abacus.workflows.band.AbacusBandWorkChain.run_bands_dos",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_شغّل_ريلاكس": "aiida_abacus.workflows.band.AbacusBandWorkChain.run_relax",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_شغّل_سكف": "aiida_abacus.workflows.band.AbacusBandWorkChain.run_scf",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_فيريفي_باندس_دوس": "aiida_abacus.workflows.band.AbacusBandWorkChain.verify_bands_dos",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_فيريفي_ريلاكس": "aiida_abacus.workflows.band.AbacusBandWorkChain.verify_relax",
    "مكتبة_وركفلوس_باند_اباكوس_باند_ورك_سلسلة_فيريفي_سكف": "aiida_abacus.workflows.band.AbacusBandWorkChain.verify_scf",
    "مكتبة_وركفلوس_باند_سيكباث_ستروكتور_اناليسيس": "aiida_abacus.workflows.band.seekpath_structure_analysis",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_جلب_بروتوكول_فيليباث": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.get_protocol_filepath",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_جلب_بويلدير_فروم_بروتوكول": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.get_builder_from_protocol",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_ديفين": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.define",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_ريسولتس": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.results",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_سيتوب": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.setup",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_شاولد_شغّل_ريلاكس": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.should_run_relax",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_شاولد_شغّل_فينال_سكف": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.should_run_final_scf",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_شغّل_ريلاكس": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.run_relax",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_شغّل_فينال_سكف": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.run_final_scf",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_عند_تيرميناتيد": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.on_terminated",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_ينسبيكت_ريلاكس": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.inspect_relax",
    "مكتبة_وركفلوس_ريلاكس_اباكوس_ريلاكس_ورك_سلسلة_ينسبيكت_فينال_سكف": "aiida_abacus.workflows.relax.AbacusRelaxWorkChain.inspect_final_scf",
    "مكتبة_وركفلوس_ريلاكس_فاليدات_ريلاكس_ينبوتس": "aiida_abacus.workflows.relax.validate_relax_inputs",
}

AIIDA_ABACUS_CONSTS = {
    "مكتبة_هيلبيرس_لوكالهوست_NAME": "aiida_abacus.helpers.LOCALHOST_NAME",
}

IMPORT_MODULES = ['aiida_abacus', 'aiida_abacus.calculations', 'aiida_abacus.common', 'aiida_abacus.common.opthold', 'aiida_abacus.data', 'aiida_abacus.data.orbital', 'aiida_abacus.group.orb_group', 'aiida_abacus.helpers', 'aiida_abacus.parsers.abacus', 'aiida_abacus.parsers.raw_parsers', 'aiida_abacus.workflows.band', 'aiida_abacus.workflows.base', 'aiida_abacus.workflows.relax']
IMPORT_CHECK = r"(?<![\w.])(?:aiida_abacus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIIDA_ABACUS_HELP = [
    "# aiida_abacus - مكتبة aiida_abacus للغة APL",
]

_AIIDA_ABACUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiida_abacus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIIDA_ABACUS_CONSTS:
        return AIIDA_ABACUS_CONSTS[word]
    if word in AIIDA_ABACUS_FUNCS:
        return AIIDA_ABACUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIIDA_ABACUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIIDA_ABACUS_TOKEN.sub(_aiida_abacus_replace, text)
