"""مولّد تلقائياً — مكتبة mediafile لـ APL.

مكتبة mediafile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mediafile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEDIAFILE_FUNCS = {
    "ميديافيل_ستوراج_أساس_ساوند_تشيك_ستوراج_ستيل_ميكسين": "mediafile.storage.base.SoundCheckStorageStyleMixin",
    "ميديافيل_ستوراج_أساس_ساوند_تشيك_ستوراج_ستيل_ميكسين_جلب": "mediafile.storage.base.SoundCheckStorageStyleMixin.get",
    "ميديافيل_ستوراج_أساس_ساوند_تشيك_ستوراج_ستيل_ميكسين_ضبط": "mediafile.storage.base.SoundCheckStorageStyleMixin.set",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل": "mediafile.storage.base.StorageStyle",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_احذف": "mediafile.storage.base.StorageStyle.delete",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_جلب": "mediafile.storage.base.StorageStyle.get",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.base.StorageStyle.deserialize",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_ستور": "mediafile.storage.base.StorageStyle.store",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_سيرياليز": "mediafile.storage.base.StorageStyle.serialize",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_ضبط": "mediafile.storage.base.StorageStyle.set",
    "ميديافيل_ستوراج_أساس_ستوراج_ستيل_فيتش": "mediafile.storage.base.StorageStyle.fetch",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل": "mediafile.storage.base.ListStorageStyle",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل_جلب": "mediafile.storage.base.ListStorageStyle.get",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل_جلب_قائمة": "mediafile.storage.base.ListStorageStyle.get_list",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل_ستور": "mediafile.storage.base.ListStorageStyle.store",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل_ضبط": "mediafile.storage.base.ListStorageStyle.set",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل_ضبط_قائمة": "mediafile.storage.base.ListStorageStyle.set_list",
    "ميديافيل_ستوراج_أساس_قائمة_ستوراج_ستيل_فيتش": "mediafile.storage.base.ListStorageStyle.fetch",
    "ميديافيل_ستوراج_اب_AP_يف_2_يماج_ستوراج_ستيل": "mediafile.storage.ape.APEv2ImageStorageStyle",
    "ميديافيل_ستوراج_اب_AP_يف_2_يماج_ستوراج_ستيل_احذف": "mediafile.storage.ape.APEv2ImageStorageStyle.delete",
    "ميديافيل_ستوراج_اب_AP_يف_2_يماج_ستوراج_ستيل_ضبط_قائمة": "mediafile.storage.ape.APEv2ImageStorageStyle.set_list",
    "ميديافيل_ستوراج_اب_AP_يف_2_يماج_ستوراج_ستيل_فيتش": "mediafile.storage.ape.APEv2ImageStorageStyle.fetch",
    "ميديافيل_ستوراج_افس_ASF_ستوراج_ستيل": "mediafile.storage.afs.ASFStorageStyle",
    "ميديافيل_ستوراج_افس_ASF_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.afs.ASFStorageStyle.deserialize",
    "ميديافيل_ستوراج_افس_ASF_يماج_ستوراج_ستيل": "mediafile.storage.afs.ASFImageStorageStyle",
    "ميديافيل_ستوراج_افس_ASF_يماج_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.afs.ASFImageStorageStyle.deserialize",
    "ميديافيل_ستوراج_افس_ASF_يماج_ستوراج_ستيل_سيرياليز": "mediafile.storage.afs.ASFImageStorageStyle.serialize",
    "ميديافيل_ستوراج_فلاك_فلاك_يماج_ستوراج_ستيل": "mediafile.storage.flac.FlacImageStorageStyle",
    "ميديافيل_ستوراج_فلاك_فلاك_يماج_ستوراج_ستيل_احذف": "mediafile.storage.flac.FlacImageStorageStyle.delete",
    "ميديافيل_ستوراج_فلاك_فلاك_يماج_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.flac.FlacImageStorageStyle.deserialize",
    "ميديافيل_ستوراج_فلاك_فلاك_يماج_ستوراج_ستيل_ستور": "mediafile.storage.flac.FlacImageStorageStyle.store",
    "ميديافيل_ستوراج_فلاك_فلاك_يماج_ستوراج_ستيل_سيرياليز": "mediafile.storage.flac.FlacImageStorageStyle.serialize",
    "ميديافيل_ستوراج_فلاك_فلاك_يماج_ستوراج_ستيل_فيتش": "mediafile.storage.flac.FlacImageStorageStyle.fetch",
    "ميديافيل_ستوراج_فوربيس_فوربيس_يماج_ستوراج_ستيل": "mediafile.storage.vorbis.VorbisImageStorageStyle",
    "ميديافيل_ستوراج_فوربيس_فوربيس_يماج_ستوراج_ستيل_ستور": "mediafile.storage.vorbis.VorbisImageStorageStyle.store",
    "ميديافيل_ستوراج_فوربيس_فوربيس_يماج_ستوراج_ستيل_سيرياليز": "mediafile.storage.vorbis.VorbisImageStorageStyle.serialize",
    "ميديافيل_ستوراج_فوربيس_فوربيس_يماج_ستوراج_ستيل_فيتش": "mediafile.storage.vorbis.VorbisImageStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_SYLT_ستوراج_ستيل": "mediafile.storage.mp3.MP3SYLTStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_SYLT_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.mp3.MP3SYLTStorageStyle.deserialize",
    "ميديافيل_ستوراج_مب_3_MP_3_SYLT_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3SYLTStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_SYLT_ستوراج_ستيل_سيرياليز": "mediafile.storage.mp3.MP3SYLTStorageStyle.serialize",
    "ميديافيل_ستوراج_مب_3_MP_3_SYLT_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3SYLTStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_UFID_ستوراج_ستيل": "mediafile.storage.mp3.MP3UFIDStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_UFID_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3UFIDStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_UFID_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3UFIDStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_بيوبل_ستوراج_ستيل": "mediafile.storage.mp3.MP3PeopleStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_بيوبل_ستوراج_ستيل_احذف": "mediafile.storage.mp3.MP3PeopleStorageStyle.delete",
    "ميديافيل_ستوراج_مب_3_MP_3_بيوبل_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3PeopleStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_بيوبل_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3PeopleStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_ديسك_ستوراج_ستيل": "mediafile.storage.mp3.MP3DescStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_ديسك_ستوراج_ستيل_احذف": "mediafile.storage.mp3.MP3DescStorageStyle.delete",
    "ميديافيل_ستوراج_مب_3_MP_3_ديسك_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3DescStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_ديسك_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3DescStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_ساوند_تشيك_ستوراج_ستيل": "mediafile.storage.mp3.MP3SoundCheckStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_ستوراج_ستيل": "mediafile.storage.mp3.MP3StorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3StorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3StorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_سلاش_باك_ستوراج_ستيل": "mediafile.storage.mp3.MP3SlashPackStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_سلاش_باك_ستوراج_ستيل_احذف": "mediafile.storage.mp3.MP3SlashPackStorageStyle.delete",
    "ميديافيل_ستوراج_مب_3_MP_3_سلاش_باك_ستوراج_ستيل_جلب": "mediafile.storage.mp3.MP3SlashPackStorageStyle.get",
    "ميديافيل_ستوراج_مب_3_MP_3_سلاش_باك_ستوراج_ستيل_ضبط": "mediafile.storage.mp3.MP3SlashPackStorageStyle.set",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_بيوبل_ستوراج_ستيل": "mediafile.storage.mp3.MP3ListPeopleStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_بيوبل_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3ListPeopleStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_بيوبل_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3ListPeopleStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_ديسك_ستوراج_ستيل": "mediafile.storage.mp3.MP3ListDescStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_ديسك_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3ListDescStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_ديسك_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3ListDescStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_ستوراج_ستيل": "mediafile.storage.mp3.MP3ListStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3ListStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_قائمة_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3ListStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_3_MP_3_يماج_ستوراج_ستيل": "mediafile.storage.mp3.MP3ImageStorageStyle",
    "ميديافيل_ستوراج_مب_3_MP_3_يماج_ستوراج_ستيل_احذف": "mediafile.storage.mp3.MP3ImageStorageStyle.delete",
    "ميديافيل_ستوراج_مب_3_MP_3_يماج_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.mp3.MP3ImageStorageStyle.deserialize",
    "ميديافيل_ستوراج_مب_3_MP_3_يماج_ستوراج_ستيل_ستور": "mediafile.storage.mp3.MP3ImageStorageStyle.store",
    "ميديافيل_ستوراج_مب_3_MP_3_يماج_ستوراج_ستيل_سيرياليز": "mediafile.storage.mp3.MP3ImageStorageStyle.serialize",
    "ميديافيل_ستوراج_مب_3_MP_3_يماج_ستوراج_ستيل_فيتش": "mediafile.storage.mp3.MP3ImageStorageStyle.fetch",
    "ميديافيل_ستوراج_مب_4_MP_4_ساوند_تشيك_ستوراج_ستيل": "mediafile.storage.mp4.MP4SoundCheckStorageStyle",
    "ميديافيل_ستوراج_مب_4_MP_4_ستوراج_ستيل": "mediafile.storage.mp4.MP4StorageStyle",
    "ميديافيل_ستوراج_مب_4_MP_4_ستوراج_ستيل_سيرياليز": "mediafile.storage.mp4.MP4StorageStyle.serialize",
    "ميديافيل_ستوراج_مب_4_MP_4_صف_ستوراج_ستيل": "mediafile.storage.mp4.MP4TupleStorageStyle",
    "ميديافيل_ستوراج_مب_4_MP_4_صف_ستوراج_ستيل_احذف": "mediafile.storage.mp4.MP4TupleStorageStyle.delete",
    "ميديافيل_ستوراج_مب_4_MP_4_صف_ستوراج_ستيل_جلب": "mediafile.storage.mp4.MP4TupleStorageStyle.get",
    "ميديافيل_ستوراج_مب_4_MP_4_صف_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.mp4.MP4TupleStorageStyle.deserialize",
    "ميديافيل_ستوراج_مب_4_MP_4_صف_ستوراج_ستيل_ضبط": "mediafile.storage.mp4.MP4TupleStorageStyle.set",
    "ميديافيل_ستوراج_مب_4_MP_4_قائمة_ستوراج_ستيل": "mediafile.storage.mp4.MP4ListStorageStyle",
    "ميديافيل_ستوراج_مب_4_MP_4_منطقي_ستوراج_ستيل": "mediafile.storage.mp4.MP4BoolStorageStyle",
    "ميديافيل_ستوراج_مب_4_MP_4_منطقي_ستوراج_ستيل_جلب": "mediafile.storage.mp4.MP4BoolStorageStyle.get",
    "ميديافيل_ستوراج_مب_4_MP_4_منطقي_ستوراج_ستيل_جلب_قائمة": "mediafile.storage.mp4.MP4BoolStorageStyle.get_list",
    "ميديافيل_ستوراج_مب_4_MP_4_منطقي_ستوراج_ستيل_ضبط": "mediafile.storage.mp4.MP4BoolStorageStyle.set",
    "ميديافيل_ستوراج_مب_4_MP_4_منطقي_ستوراج_ستيل_ضبط_قائمة": "mediafile.storage.mp4.MP4BoolStorageStyle.set_list",
    "ميديافيل_ستوراج_مب_4_MP_4_يماج_ستوراج_ستيل": "mediafile.storage.mp4.MP4ImageStorageStyle",
    "ميديافيل_ستوراج_مب_4_MP_4_يماج_ستوراج_ستيل_ديسيرياليز": "mediafile.storage.mp4.MP4ImageStorageStyle.deserialize",
    "ميديافيل_ستوراج_مب_4_MP_4_يماج_ستوراج_ستيل_سيرياليز": "mediafile.storage.mp4.MP4ImageStorageStyle.serialize",
    "ميديافيل_فيلدس_Q_رقم_فيلد": "mediafile.fields.QNumberField",
    "ميديافيل_فيلدس_تاريخ_عنصر_فيلد": "mediafile.fields.DateItemField",
    "ميديافيل_فيلدس_تاريخ_فيلد": "mediafile.fields.DateField",
    "ميديافيل_فيلدس_تاريخ_فيلد_سنة_فيلد": "mediafile.fields.DateField.year_field",
    "ميديافيل_فيلدس_تاريخ_فيلد_شهر_فيلد": "mediafile.fields.DateField.month_field",
    "ميديافيل_فيلدس_تاريخ_فيلد_يوم_فيلد": "mediafile.fields.DateField.day_field",
    "ميديافيل_فيلدس_قائمة_ميديا_فيلد": "mediafile.fields.ListMediaField",
    "ميديافيل_فيلدس_قائمة_ميديا_فيلد_سينجل_فيلد": "mediafile.fields.ListMediaField.single_field",
    "ميديافيل_فيلدس_كوفير_ارت_فيلد": "mediafile.fields.CoverArtField",
    "ميديافيل_فيلدس_كوفير_ارت_فيلد_جويس_كوفير_يماج": "mediafile.fields.CoverArtField.guess_cover_image",
    "ميديافيل_فيلدس_ميديا_فيلد": "mediafile.fields.MediaField",
    "ميديافيل_فيلدس_ميديا_فيلد_ستيليس": "mediafile.fields.MediaField.styles",
    "ميديافيل_فيلدس_يماج_قائمة_فيلد": "mediafile.fields.ImageListField",
    "ميديافيل_كونستانتس_يماج_نوع": "mediafile.constants.ImageType",
    "ميديافيل_ميديا_ملف": "mediafile.MediaFile",
    "ميديافيل_ميديا_ملف_أضف_فيلد": "mediafile.MediaFile.add_field",
    "ميديافيل_ميديا_ملف_احذف": "mediafile.MediaFile.delete",
    "ميديافيل_ميديا_ملف_اس_قاموس": "mediafile.MediaFile.as_dict",
    "ميديافيل_ميديا_ملف_حدّث": "mediafile.MediaFile.update",
    "ميديافيل_ميديا_ملف_ريدابل_فيلدس": "mediafile.MediaFile.readable_fields",
    "ميديافيل_ميديا_ملف_ساف": "mediafile.MediaFile.save",
    "ميديافيل_ميديا_ملف_فيلدس": "mediafile.MediaFile.fields",
    "ميديافيل_ميديا_ملف_مرتب_فيلدس": "mediafile.MediaFile.sorted_fields",
    "ميديافيل_وتيلس_ساوندتشيك_سك_ديكود": "mediafile.utils.soundcheck.sc_decode",
    "ميديافيل_وتيلس_ساوندتشيك_سك_ينكود": "mediafile.utils.soundcheck.sc_encode",
    "ميديافيل_وتيلس_موتاجين_غلاف_حدّث_فيليثينج": "mediafile.utils.mutagen_wrapper.update_filething",
    "ميديافيل_وتيلس_موتاجين_غلاف_لودفيل": "mediafile.utils.mutagen_wrapper.loadfile",
    "ميديافيل_وتيلس_موتاجين_غلاف_موتاجين_استدعاء": "mediafile.utils.mutagen_wrapper.mutagen_call",
    "ميديافيل_وتيلس_نوع_كونفيرسيون_ساف_كاست": "mediafile.utils.type_conversion.safe_cast",
    "ميديافيل_وتيلس_يماج_يماج": "mediafile.utils.image.Image",
    "ميديافيل_وتيلس_يماج_يماج_ميم_نوع": "mediafile.utils.image.image_mime_type",
    "ميديافيل_وتيلس_يماج_يماج_يكستينسيون": "mediafile.utils.image.image_extension",
    "ميديافيل_يكسيبتيونس_ملف_نوع_خطأ": "mediafile.exceptions.FileTypeError",
    "ميديافيل_يكسيبتيونس_موتاجين_خطأ": "mediafile.exceptions.MutagenError",
    "ميديافيل_يكسيبتيونس_ميديا_ملف_خطأ": "mediafile.exceptions.MediaFileError",
    "ميديافيل_يكسيبتيونس_ونريدابل_ملف_خطأ": "mediafile.exceptions.UnreadableFileError",
}

MEDIAFILE_CONSTS = {
}

IMPORT_MODULES = ['mediafile', 'mediafile.constants', 'mediafile.exceptions', 'mediafile.fields', 'mediafile.storage.afs', 'mediafile.storage.ape', 'mediafile.storage.base', 'mediafile.storage.flac', 'mediafile.storage.mp3', 'mediafile.storage.mp4', 'mediafile.storage.vorbis', 'mediafile.utils.image', 'mediafile.utils.mutagen_wrapper', 'mediafile.utils.soundcheck', 'mediafile.utils.type_conversion']
IMPORT_CHECK = r"(?<![\w.])(?:mediafile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEDIAFILE_HELP = [
    "# mediafile - مكتبة mediafile للغة APL",
]

_MEDIAFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mediafile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEDIAFILE_CONSTS:
        return MEDIAFILE_CONSTS[word]
    if word in MEDIAFILE_FUNCS:
        return MEDIAFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEDIAFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEDIAFILE_TOKEN.sub(_mediafile_replace, text)
