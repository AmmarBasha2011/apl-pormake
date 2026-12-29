Last updated: 2026-12-07

# مكتبة pormake للغة APL

مكتبة pormake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pormake`.

## التثبيت

```
عمار مكتبة تحميل pormake
```

أو من داخل مشروعك:

```apl
استورد pormake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pormake`، فلازم تكون متسطبة:

```
pip install pormake
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 64، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بورماك_بويلدير_بويلدير` | `pormake.builder.Builder` | دالة |
| `بورماك_بويلدير_بويلدير_بويلد` | `pormake.builder.Builder.build` | دالة |
| `بورماك_بويلدير_بويلدير_بويلد_حسب_نوع` | `pormake.builder.Builder.build_by_type` | دالة |
| `بورماك_بويلدير_بويلدير_ماك_بس_حسب_نوع` | `pormake.builder.Builder.make_bbs_by_type` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك` | `pormake.building_block.BuildingBlock` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_اكتب_سيف` | `pormake.building_block.BuildingBlock.write_cif` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_انسخ` | `pormake.building_block.BuildingBlock.copy` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_تشيك_بوندس` | `pormake.building_block.BuildingBlock.check_bonds` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_ضبط_سينترويد` | `pormake.building_block.BuildingBlock.set_centroid` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_عرض` | `pormake.building_block.BuildingBlock.view` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_كالكولات_بوندس` | `pormake.building_block.BuildingBlock.calculate_bonds` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_لوكال_ستروكتور` | `pormake.building_block.BuildingBlock.local_structure` | دالة |
| `بورماك_بويلدينج_بلوك_بويلدينج_بلوك_ماك_تشيرال_بويلدينج_بلوك` | `pormake.building_block.BuildingBlock.make_chiral_building_block` | دالة |
| `بورماك_توبولوجي_توبولوجي` | `pormake.topology.Topology` | دالة |
| `بورماك_توبولوجي_توبولوجي_اكتب_سيف` | `pormake.topology.Topology.write_cif` | دالة |
| `بورماك_توبولوجي_توبولوجي_انسخ` | `pormake.topology.Topology.copy` | دالة |
| `بورماك_توبولوجي_توبولوجي_تشيك_فاليديتي` | `pormake.topology.Topology.check_validity` | دالة |
| `بورماك_توبولوجي_توبولوجي_تشيك_كورديناتيون_أرقام` | `pormake.topology.Topology.check_coordination_numbers` | دالة |
| `بورماك_توبولوجي_توبولوجي_تشيك_يدج_زيروسوم` | `pormake.topology.Topology.check_edge_zerosum` | دالة |
| `بورماك_توبولوجي_توبولوجي_جلب_نود_نوع` | `pormake.topology.Topology.get_node_type` | دالة |
| `بورماك_توبولوجي_توبولوجي_جلب_نيغبور_ينديسيس` | `pormake.topology.Topology.get_neighbor_indices` | دالة |
| `بورماك_توبولوجي_توبولوجي_جلب_يدج_طول` | `pormake.topology.Topology.get_edge_length` | دالة |
| `بورماك_توبولوجي_توبولوجي_جلب_يدج_نوع` | `pormake.topology.Topology.get_edge_type` | دالة |
| `بورماك_توبولوجي_توبولوجي_حدّث_بروبيرتيس` | `pormake.topology.Topology.update_properties` | دالة |
| `بورماك_توبولوجي_توبولوجي_ديسكريب` | `pormake.topology.Topology.describe` | دالة |
| `بورماك_توبولوجي_توبولوجي_عرض` | `pormake.topology.Topology.view` | دالة |
| `بورماك_توبولوجي_توبولوجي_كالكولات_بروبيرتيس` | `pormake.topology.Topology.calculate_properties` | دالة |
| `بورماك_توبولوجي_توبولوجي_لوكال_ستروكتور` | `pormake.topology.Topology.local_structure` | دالة |
| `بورماك_داتاباس_داتاباس` | `pormake.database.Database` | دالة |
| `بورماك_داتاباس_داتاباس_جلب_ب` | `pormake.database.Database.get_bb` | دالة |
| `بورماك_داتاباس_داتاباس_جلب_بويلدينج_بلوك` | `pormake.database.Database.get_building_block` | دالة |
| `بورماك_داتاباس_داتاباس_جلب_توبو` | `pormake.database.Database.get_topo` | دالة |
| `بورماك_داتاباس_داتاباس_جلب_توبولوجي` | `pormake.database.Database.get_topology` | دالة |
| `بورماك_داتاباس_داتاباس_سيرياليز` | `pormake.database.Database.serialize` | دالة |
| `بورماك_سجل_ديسابل_برينت` | `pormake.log.disable_print` | دالة |
| `بورماك_سجل_ديسابل_ملف_برينت` | `pormake.log.disable_file_print` | دالة |
| `بورماك_سجل_ينابل_برينت` | `pormake.log.enable_print` | دالة |
| `بورماك_سجل_ينابل_ملف_برينت` | `pormake.log.enable_file_print` | دالة |
| `بورماك_سكالير_سكالير` | `pormake.scaler.Scaler` | دالة |
| `بورماك_سكالير_سكالير_سكال` | `pormake.scaler.Scaler.scale` | دالة |
| `بورماك_فراميورك_فراميورك` | `pormake.framework.Framework` | دالة |
| `بورماك_فراميورك_فراميورك_اكتب_سيف` | `pormake.framework.Framework.write_cif` | دالة |
| `بورماك_فراميورك_فراميورك_عرض` | `pormake.framework.Framework.view` | دالة |
| `بورماك_فراميورك_فراميورك_وراب` | `pormake.framework.Framework.wrap` | دالة |
| `بورماك_لوكاتور_جد_بيست_بيرموتاتيون` | `pormake.locator.find_best_permutation` | دالة |
| `بورماك_لوكاتور_جد_بيست_ورينتاتيون` | `pormake.locator.find_best_orientation` | دالة |
| `بورماك_لوكاتور_لوكاتور` | `pormake.locator.Locator` | دالة |
| `بورماك_لوكاتور_لوكاتور_كالكولات_رمسد` | `pormake.locator.Locator.calculate_rmsd` | دالة |
| `بورماك_لوكاتور_لوكاتور_لوكات` | `pormake.locator.Locator.locate` | دالة |
| `بورماك_لوكاتور_لوكاتور_لوكات_ويث_بيرموتاتيون` | `pormake.locator.Locator.locate_with_permutation` | دالة |
| `بورماك_لوكال_ستروكتور_لوكال_ستروكتور` | `pormake.local_structure.LocalStructure` | دالة |
| `بورماك_لوكال_ستروكتور_لوكال_ستروكتور_اكتب_سيف` | `pormake.local_structure.LocalStructure.write_cif` | دالة |
| `بورماك_لوكال_ستروكتور_لوكال_ستروكتور_عرض` | `pormake.local_structure.LocalStructure.view` | دالة |
| `بورماك_لوكال_ستروكتور_لوكال_ستروكتور_نورماليز_بوسيتيونس` | `pormake.local_structure.LocalStructure.normalize_positions` | دالة |
| `بورماك_نيغبور_قائمة_نيغبور` | `pormake.neighbor_list.Neighbor` | دالة |
| `بورماك_نيغبور_قائمة_نيغبور_قائمة` | `pormake.neighbor_list.NeighborList` | دالة |
| `بورماك_نيغبور_قائمة_نيغبور_قائمة_ديستانك_باسيد_بويلد` | `pormake.neighbor_list.NeighborList.distance_based_build` | دالة |
| `بورماك_نيغبور_قائمة_نيغبور_قائمة_ضبط_بيانات` | `pormake.neighbor_list.NeighborList.set_data` | دالة |
| `بورماك_نيغبور_قائمة_نيغبور_قائمة_نيريست_تو_باسيد_بويلد` | `pormake.neighbor_list.NeighborList.nearest_two_based_build` | دالة |
| `بورماك_وتيلس_اقرأ_بوديلينج_بلوك_كسيز` | `pormake.utils.read_budiling_block_xyz` | دالة |
| `بورماك_وتيلس_اقرأ_كجد` | `pormake.utils.read_cgd` | دالة |
| `بورماك_وتيلس_اكتب_موليكول_سيف` | `pormake.utils.write_molecule_cif` | دالة |
| `بورماك_وتيلس_باوند_قيم` | `pormake.utils.bound_values` | دالة |
| `بورماك_وتيلس_كوفالينت_نيغبور_قائمة` | `pormake.utils.covalent_neighbor_list` | دالة |
