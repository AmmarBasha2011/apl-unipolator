"""مولّد تلقائياً — مكتبة unipolator لـ APL.

مكتبة unipolator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unipolator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIPOLATOR_FUNCS = {
    "ونيبولاتور_اوتوبينينج_H_فروم_ك": "unipolator.autobinning.H_from_c",
    "ونيبولاتور_اوتوبينينج_I_ريست_فروم_تر_M_بينس": "unipolator.autobinning.I_rest_from_tr_M_bins",
    "ونيبولاتور_اوتوبينينج_I_فروم_تر_M": "unipolator.autobinning.I_from_tr_M",
    "ونيبولاتور_اوتوبينينج_I_فروم_تر_M_بينس": "unipolator.autobinning.I_from_tr_M_bins",
    "ونيبولاتور_اوتوبينينج_I_ي_فروم_تر_M_بينس": "unipolator.autobinning.I_i_from_tr_M_bins",
    "ونيبولاتور_اوتوبينينج_UI_ديريكتيونال_وفيرلاب_تراسيس": "unipolator.autobinning.UI_directional_overlap_traces",
    "ونيبولاتور_اوتوبينينج_جلب_بيديريكتيونال_وفيرلاب_وبيراتورس": "unipolator.autobinning.get_bidirectional_overlap_operators",
    "ونيبولاتور_اوتوبينينج_داج": "unipolator.autobinning.Dag",
    "ونيبولاتور_اوتوبينينج_ذاكرة_مؤقتة_حجم_تشانج_حسب_دير": "unipolator.autobinning.cache_size_change_by_dir",
    "ونيبولاتور_اوتوبينينج_ذاكرة_مؤقتة_حجم_حسب_بينس": "unipolator.autobinning.cache_size_by_bins",
    "ونيبولاتور_اوتوبينينج_سيبارات_كل_ينديكسيس": "unipolator.autobinning.separate_all_indexes",
    "ونيبولاتور_اوتوبينينج_سيبارات_ينديكسيس": "unipolator.autobinning.separate_indexes",
    "ونيبولاتور_اوتوبينينج_فم_سجل_مول": "unipolator.autobinning.vm_log_mul",
    "ونيبولاتور_اوتوبينينج_فم_يكسب_مول": "unipolator.autobinning.vm_exp_mul",
    "ونيبولاتور_اوتوبينينج_فيكسفيك": "unipolator.autobinning.vecxvec",
    "ونيبولاتور_اوتوبينينج_لوجم_U": "unipolator.autobinning.logmU",
    "ونيبولاتور_اوتوبينينج_لوجم_U_أجزاء": "unipolator.autobinning.logmU_parts",
    "ونيبولاتور_اوتوبينينج_ماك_بوردير_ونيتاريس": "unipolator.autobinning.make_border_unitaries",
    "ونيبولاتور_اوتوبينينج_ماك_ينتيربولاتيون_تيرمس": "unipolator.autobinning.make_interpolation_terms",
    "ونيبولاتور_اوتوبينينج_ند_ينتيربولاتيون_كور_تيرم": "unipolator.autobinning.nd_interpolation_core_term",
    "ونيبولاتور_اوتوبينينج_وبتيمال_بينينج": "unipolator.autobinning.optimal_binning",
    "ونيبولاتور_اوتوبينينج_وبتيموم_الونج_سينجل_ديريكتيون": "unipolator.autobinning.optimum_along_single_direction",
    "ونيبولاتور_اوتوبينينج_وبتيميز_بينينج": "unipolator.autobinning.optimize_binning",
    "ونيبولاتور_اوتوبينينج_ونيتاري_يج": "unipolator.autobinning.unitary_eig",
    "ونيبولاتور_اوتوبينينج_يكسبم_H": "unipolator.autobinning.expmH",
    "ونيبولاتور_اوتوبينينج_يكسبم_H_س": "unipolator.autobinning.expm_H_s",
    "ونيبولاتور_اوتوبينينج_يكسبم_H_فروم_يج": "unipolator.autobinning.expmH_from_Eig",
    "ونيبولاتور_اوتوبينينج_ينتيربولاتيون_كور_تيرم": "unipolator.autobinning.interpolation_core_term",
    "ونيبولاتور_اوتوبينينج_ينفيديليتي_تشانج_حسب_دير": "unipolator.autobinning.infidelity_change_by_dir",
    "ونيبولاتور_تروتير_سيستيم_تروتير_سيستيم": "unipolator.trotter_system.Trotter_System",
    "ونيبولاتور_تروتير_سيستيم_تروتير_سيستيم_جلب_ذاكرة_مؤقتة": "unipolator.trotter_system.Trotter_System.get_cache",
    "ونيبولاتور_تروتير_سيستيم_تروتير_سيستيم_يكسبم_H": "unipolator.trotter_system.Trotter_System.expmH",
    "ونيبولاتور_تروتير_سيستيم_تروتير_سيستيم_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.trotter_system.Trotter_System.expmH_pulse_no_multiply",
    "ونيبولاتور_تروتير_سيستيم_فيكتور_تروتير_سيستيم_فيكتور": "unipolator.trotter_system_vector.Trotter_System_vector",
    "ونيبولاتور_تروتير_سيستيم_فيكتور_تروتير_سيستيم_فيكتور_تشانج_م": "unipolator.trotter_system_vector.Trotter_System_vector.change_m",
    "ونيبولاتور_تروتير_سيستيم_فيكتور_تروتير_سيستيم_فيكتور_جلب_ذاكرة_مؤقتة": "unipolator.trotter_system_vector.Trotter_System_vector.get_cache",
    "ونيبولاتور_تروتير_سيستيم_فيكتور_تروتير_سيستيم_فيكتور_يكسبم_H": "unipolator.trotter_system_vector.Trotter_System_vector.expmH",
    "ونيبولاتور_تروتير_سيستيم_فيكتور_تروتير_سيستيم_فيكتور_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.trotter_system_vector.Trotter_System_vector.expmH_pulse_no_multiply",
    "ونيبولاتور_سيم_تروتير_سيستيم_سيم_تروتير_سيستيم": "unipolator.sym_trotter_system.Sym_Trotter_System",
    "ونيبولاتور_سيم_تروتير_سيستيم_سيم_تروتير_سيستيم_جلب_ذاكرة_مؤقتة": "unipolator.sym_trotter_system.Sym_Trotter_System.get_cache",
    "ونيبولاتور_سيم_تروتير_سيستيم_سيم_تروتير_سيستيم_يكسبم_H": "unipolator.sym_trotter_system.Sym_Trotter_System.expmH",
    "ونيبولاتور_سيم_تروتير_سيستيم_سيم_تروتير_سيستيم_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.sym_trotter_system.Sym_Trotter_System.expmH_pulse_no_multiply",
    "ونيبولاتور_سيم_تروتير_سيستيم_فيكتور_سيم_تروتير_سيستيم_فيكتور": "unipolator.sym_trotter_system_vector.Sym_Trotter_System_vector",
    "ونيبولاتور_سيم_تروتير_سيستيم_فيكتور_سيم_تروتير_سيستيم_فيكتور_تشانج_م": "unipolator.sym_trotter_system_vector.Sym_Trotter_System_vector.change_m",
    "ونيبولاتور_سيم_تروتير_سيستيم_فيكتور_سيم_تروتير_سيستيم_فيكتور_جلب_ذاكرة_مؤقتة": "unipolator.sym_trotter_system_vector.Sym_Trotter_System_vector.get_cache",
    "ونيبولاتور_سيم_تروتير_سيستيم_فيكتور_سيم_تروتير_سيستيم_فيكتور_يكسبم_H": "unipolator.sym_trotter_system_vector.Sym_Trotter_System_vector.expmH",
    "ونيبولاتور_سيم_تروتير_سيستيم_فيكتور_سيم_تروتير_سيستيم_فيكتور_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.sym_trotter_system_vector.Sym_Trotter_System_vector.expmH_pulse_no_multiply",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_سيم_UI": "unipolator.symmetric_unitary_interpolation.Sym_UI",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_سيم_UI_جلب_ذاكرة_مؤقتة": "unipolator.symmetric_unitary_interpolation.Sym_UI.get_cache",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_سيم_UI_جلب_سينجل_بارام": "unipolator.symmetric_unitary_interpolation.Sym_UI.get_single_param",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_سيم_UI_ضبط_وهيتش_ديفس": "unipolator.symmetric_unitary_interpolation.Sym_UI.set_which_diffs",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_سيم_UI_يكسبم_H": "unipolator.symmetric_unitary_interpolation.Sym_UI.expmH",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_سيم_UI_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.symmetric_unitary_interpolation.Sym_UI.expmH_pulse_no_multiply",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور_تشانج_م": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector.change_m",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور_جلب_ذاكرة_مؤقتة": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector.get_cache",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور_جلب_سينجل_بارام": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector.get_single_param",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور_ضبط_وهيتش_ديفس": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector.set_which_diffs",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور_يكسبم_H": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector.expmH",
    "ونيبولاتور_متماثل_ونيتاري_ينتيربولاتيون_فيكتور_سيم_UI_فيكتور_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.symmetric_unitary_interpolation_vector.Sym_UI_vector.expmH_pulse_no_multiply",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_تشانج_توليرانك": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.change_tolerance",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_تشانج_م": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.change_m",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_جلب_باراميتيرس": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.get_parameters",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_ضبط_س": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.set_s",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_ضبط_م_ستار": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.set_m_star",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_ضبط_مو": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.set_mu",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_يكسبم_H": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.expmH",
    "ونيبولاتور_هاميلتونيان_سيستيم_فيكتور_هاميلتونيان_سيستيم_فيكتور_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.hamiltonian_system_vector.Hamiltonian_System_vector.expmH_pulse_no_multiply",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم": "unipolator.hamiltonian_system.Hamiltonian_System",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_جراب": "unipolator.hamiltonian_system.Hamiltonian_System.grape",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_جلب_وهيتش_ديفس": "unipolator.hamiltonian_system.Hamiltonian_System.get_which_diffs",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_ديكسبم_H": "unipolator.hamiltonian_system.Hamiltonian_System.dexpmH",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_ضبط_وهيتش_ديفس": "unipolator.hamiltonian_system.Hamiltonian_System.set_which_diffs",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_يكسبم_H": "unipolator.hamiltonian_system.Hamiltonian_System.expmH",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_يكسبم_H_بولس": "unipolator.hamiltonian_system.Hamiltonian_System.expmH_pulse",
    "ونيبولاتور_هاميلتونيان_سيستيم_هاميلتونيان_سيستيم_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.hamiltonian_system.Hamiltonian_System.expmH_pulse_no_multiply",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI": "unipolator.unitary_interpolation.UI",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_جراب": "unipolator.unitary_interpolation.UI.grape",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_جلب_ذاكرة_مؤقتة": "unipolator.unitary_interpolation.UI.get_cache",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_جلب_سينجل_بارام": "unipolator.unitary_interpolation.UI.get_single_param",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_ديكسبم_H": "unipolator.unitary_interpolation.UI.dexpmH",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_ضبط_وهيتش_ديفس": "unipolator.unitary_interpolation.UI.set_which_diffs",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_يكسبم_H": "unipolator.unitary_interpolation.UI.expmH",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_يكسبم_H_بولس": "unipolator.unitary_interpolation.UI.expmH_pulse",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_UI_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.unitary_interpolation.UI.expmH_pulse_no_multiply",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور": "unipolator.unitary_interpolation_vector.UI_vector",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_تشانج_م": "unipolator.unitary_interpolation_vector.UI_vector.change_m",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_جلب_ذاكرة_مؤقتة": "unipolator.unitary_interpolation_vector.UI_vector.get_cache",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_جلب_سينجل_بارام": "unipolator.unitary_interpolation_vector.UI_vector.get_single_param",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_ديكسبم_H": "unipolator.unitary_interpolation_vector.UI_vector.dexpmH",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_ضبط_وهيتش_ديفس": "unipolator.unitary_interpolation_vector.UI_vector.set_which_diffs",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_يكسبم_H": "unipolator.unitary_interpolation_vector.UI_vector.expmH",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_يكسبم_H_بولس": "unipolator.unitary_interpolation_vector.UI_vector.expmH_pulse",
    "ونيبولاتور_ونيتاري_ينتيربولاتيون_فيكتور_UI_فيكتور_يكسبم_H_بولس_نو_مولتيبلي": "unipolator.unitary_interpolation_vector.UI_vector.expmH_pulse_no_multiply",
}

UNIPOLATOR_CONSTS = {
}

IMPORT_MODULES = ['unipolator', 'unipolator.autobinning', 'unipolator.hamiltonian_system', 'unipolator.hamiltonian_system_vector', 'unipolator.sym_trotter_system', 'unipolator.sym_trotter_system_vector', 'unipolator.symmetric_unitary_interpolation', 'unipolator.symmetric_unitary_interpolation_vector', 'unipolator.trotter_system', 'unipolator.trotter_system_vector', 'unipolator.unitary_interpolation', 'unipolator.unitary_interpolation_vector']
IMPORT_CHECK = r"(?<![\w.])(?:unipolator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIPOLATOR_HELP = [
    "# unipolator - مكتبة unipolator للغة APL",
]

_UNIPOLATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unipolator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIPOLATOR_CONSTS:
        return UNIPOLATOR_CONSTS[word]
    if word in UNIPOLATOR_FUNCS:
        return UNIPOLATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIPOLATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIPOLATOR_TOKEN.sub(_unipolator_replace, text)
