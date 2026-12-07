"""مولّد تلقائياً — مكتبة pormake لـ APL.

مكتبة pormake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pormake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PORMAKE_FUNCS = {
    "بورماك_بويلدير_بويلدير": "pormake.builder.Builder",
    "بورماك_بويلدير_بويلدير_بويلد": "pormake.builder.Builder.build",
    "بورماك_بويلدير_بويلدير_بويلد_حسب_نوع": "pormake.builder.Builder.build_by_type",
    "بورماك_بويلدير_بويلدير_ماك_بس_حسب_نوع": "pormake.builder.Builder.make_bbs_by_type",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك": "pormake.building_block.BuildingBlock",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_اكتب_سيف": "pormake.building_block.BuildingBlock.write_cif",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_انسخ": "pormake.building_block.BuildingBlock.copy",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_تشيك_بوندس": "pormake.building_block.BuildingBlock.check_bonds",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_ضبط_سينترويد": "pormake.building_block.BuildingBlock.set_centroid",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_عرض": "pormake.building_block.BuildingBlock.view",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_كالكولات_بوندس": "pormake.building_block.BuildingBlock.calculate_bonds",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_لوكال_ستروكتور": "pormake.building_block.BuildingBlock.local_structure",
    "بورماك_بويلدينج_بلوك_بويلدينج_بلوك_ماك_تشيرال_بويلدينج_بلوك": "pormake.building_block.BuildingBlock.make_chiral_building_block",
    "بورماك_توبولوجي_توبولوجي": "pormake.topology.Topology",
    "بورماك_توبولوجي_توبولوجي_اكتب_سيف": "pormake.topology.Topology.write_cif",
    "بورماك_توبولوجي_توبولوجي_انسخ": "pormake.topology.Topology.copy",
    "بورماك_توبولوجي_توبولوجي_تشيك_فاليديتي": "pormake.topology.Topology.check_validity",
    "بورماك_توبولوجي_توبولوجي_تشيك_كورديناتيون_أرقام": "pormake.topology.Topology.check_coordination_numbers",
    "بورماك_توبولوجي_توبولوجي_تشيك_يدج_زيروسوم": "pormake.topology.Topology.check_edge_zerosum",
    "بورماك_توبولوجي_توبولوجي_جلب_نود_نوع": "pormake.topology.Topology.get_node_type",
    "بورماك_توبولوجي_توبولوجي_جلب_نيغبور_ينديسيس": "pormake.topology.Topology.get_neighbor_indices",
    "بورماك_توبولوجي_توبولوجي_جلب_يدج_طول": "pormake.topology.Topology.get_edge_length",
    "بورماك_توبولوجي_توبولوجي_جلب_يدج_نوع": "pormake.topology.Topology.get_edge_type",
    "بورماك_توبولوجي_توبولوجي_حدّث_بروبيرتيس": "pormake.topology.Topology.update_properties",
    "بورماك_توبولوجي_توبولوجي_ديسكريب": "pormake.topology.Topology.describe",
    "بورماك_توبولوجي_توبولوجي_عرض": "pormake.topology.Topology.view",
    "بورماك_توبولوجي_توبولوجي_كالكولات_بروبيرتيس": "pormake.topology.Topology.calculate_properties",
    "بورماك_توبولوجي_توبولوجي_لوكال_ستروكتور": "pormake.topology.Topology.local_structure",
    "بورماك_داتاباس_داتاباس": "pormake.database.Database",
    "بورماك_داتاباس_داتاباس_جلب_ب": "pormake.database.Database.get_bb",
    "بورماك_داتاباس_داتاباس_جلب_بويلدينج_بلوك": "pormake.database.Database.get_building_block",
    "بورماك_داتاباس_داتاباس_جلب_توبو": "pormake.database.Database.get_topo",
    "بورماك_داتاباس_داتاباس_جلب_توبولوجي": "pormake.database.Database.get_topology",
    "بورماك_داتاباس_داتاباس_سيرياليز": "pormake.database.Database.serialize",
    "بورماك_سجل_ديسابل_برينت": "pormake.log.disable_print",
    "بورماك_سجل_ديسابل_ملف_برينت": "pormake.log.disable_file_print",
    "بورماك_سجل_ينابل_برينت": "pormake.log.enable_print",
    "بورماك_سجل_ينابل_ملف_برينت": "pormake.log.enable_file_print",
    "بورماك_سكالير_سكالير": "pormake.scaler.Scaler",
    "بورماك_سكالير_سكالير_سكال": "pormake.scaler.Scaler.scale",
    "بورماك_فراميورك_فراميورك": "pormake.framework.Framework",
    "بورماك_فراميورك_فراميورك_اكتب_سيف": "pormake.framework.Framework.write_cif",
    "بورماك_فراميورك_فراميورك_عرض": "pormake.framework.Framework.view",
    "بورماك_فراميورك_فراميورك_وراب": "pormake.framework.Framework.wrap",
    "بورماك_لوكاتور_جد_بيست_بيرموتاتيون": "pormake.locator.find_best_permutation",
    "بورماك_لوكاتور_جد_بيست_ورينتاتيون": "pormake.locator.find_best_orientation",
    "بورماك_لوكاتور_لوكاتور": "pormake.locator.Locator",
    "بورماك_لوكاتور_لوكاتور_كالكولات_رمسد": "pormake.locator.Locator.calculate_rmsd",
    "بورماك_لوكاتور_لوكاتور_لوكات": "pormake.locator.Locator.locate",
    "بورماك_لوكاتور_لوكاتور_لوكات_ويث_بيرموتاتيون": "pormake.locator.Locator.locate_with_permutation",
    "بورماك_لوكال_ستروكتور_لوكال_ستروكتور": "pormake.local_structure.LocalStructure",
    "بورماك_لوكال_ستروكتور_لوكال_ستروكتور_اكتب_سيف": "pormake.local_structure.LocalStructure.write_cif",
    "بورماك_لوكال_ستروكتور_لوكال_ستروكتور_عرض": "pormake.local_structure.LocalStructure.view",
    "بورماك_لوكال_ستروكتور_لوكال_ستروكتور_نورماليز_بوسيتيونس": "pormake.local_structure.LocalStructure.normalize_positions",
    "بورماك_نيغبور_قائمة_نيغبور": "pormake.neighbor_list.Neighbor",
    "بورماك_نيغبور_قائمة_نيغبور_قائمة": "pormake.neighbor_list.NeighborList",
    "بورماك_نيغبور_قائمة_نيغبور_قائمة_ديستانك_باسيد_بويلد": "pormake.neighbor_list.NeighborList.distance_based_build",
    "بورماك_نيغبور_قائمة_نيغبور_قائمة_ضبط_بيانات": "pormake.neighbor_list.NeighborList.set_data",
    "بورماك_نيغبور_قائمة_نيغبور_قائمة_نيريست_تو_باسيد_بويلد": "pormake.neighbor_list.NeighborList.nearest_two_based_build",
    "بورماك_وتيلس_اقرأ_بوديلينج_بلوك_كسيز": "pormake.utils.read_budiling_block_xyz",
    "بورماك_وتيلس_اقرأ_كجد": "pormake.utils.read_cgd",
    "بورماك_وتيلس_اكتب_موليكول_سيف": "pormake.utils.write_molecule_cif",
    "بورماك_وتيلس_باوند_قيم": "pormake.utils.bound_values",
    "بورماك_وتيلس_كوفالينت_نيغبور_قائمة": "pormake.utils.covalent_neighbor_list",
}

PORMAKE_CONSTS = {
}

IMPORT_MODULES = ['pormake', 'pormake.builder', 'pormake.building_block', 'pormake.database', 'pormake.framework', 'pormake.local_structure', 'pormake.locator', 'pormake.log', 'pormake.neighbor_list', 'pormake.scaler', 'pormake.topology', 'pormake.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pormake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PORMAKE_HELP = [
    "# pormake - مكتبة pormake للغة APL",
]

_PORMAKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pormake_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PORMAKE_CONSTS:
        return PORMAKE_CONSTS[word]
    if word in PORMAKE_FUNCS:
        return PORMAKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PORMAKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PORMAKE_TOKEN.sub(_pormake_replace, text)
