"""مولّد تلقائياً — مكتبة supervisord_dependent_startup لـ APL.

مكتبة supervisord_dependent_startup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية supervisord_dependent_startup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPERVISORD_DEPENDENT_STARTUP_FUNCS = {
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_إعداد_بارسير": "supervisord_dependent_startup.supervisord_dependent_startup.ConfigParser",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_إعداد_بارسير_سافيجيت": "supervisord_dependent_startup.supervisord_dependent_startup.ConfigParser.safeget",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_بدء_سيرفيك": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.start_service",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_جلب_بروكس": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.get_procs",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_جلب_سيرفيك_حالة_نص": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.get_service_state_str",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_جلب_سيرفيك_ستاتيس": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.get_service_states",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_حدّث_بروك_معلومات": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.update_proc_info",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_حدّث_جمّع_بروكس": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.update_group_procs",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_بروسيس_هاندلير_هل_ستارتابل": "supervisord_dependent_startup.supervisord_dependent_startup.ProcessHandler.is_startable",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_جلب_إعداد_سيرتش_باثس": "supervisord_dependent_startup.supervisord_dependent_startup.get_config_search_paths",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_جلب_سجل_ليفيل_فروم_نص": "supervisord_dependent_startup.supervisord_dependent_startup.get_log_level_from_string",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_جلب_كل_كونفيجس": "supervisord_dependent_startup.supervisord_dependent_startup.get_all_configs",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_جلب_نص_فروم_سجل_ليفيل": "supervisord_dependent_startup.supervisord_dependent_startup.get_str_from_log_level",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_اكتب_ستدير": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.write_stderr",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_بارس_يفينت_هيديرس": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.parse_event_headers",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_بدء_سيرفيسيس": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.start_services",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_جلب_يفينت": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.get_event",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_حمّل_إعداد": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.load_config",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_خطأ": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartupError",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_شغّل": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.run",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_شغّل_اند_ليستين": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.run_and_listen",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_ليستين": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.listen",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_ديبيندينت_ستارتوب_هاندل_يفينت": "supervisord_dependent_startup.supervisord_dependent_startup.DependentStartup.handle_event",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسور_بروسيس_ستاتيس": "supervisord_dependent_startup.supervisord_dependent_startup.SupervisorProcessStates",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسور_بروسيس_ستاتيس_بروسيس_حالة_يفينت_إلى_نص": "supervisord_dependent_startup.supervisord_dependent_startup.SupervisorProcessStates.process_state_event_to_string",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسور_بروسيس_ستاتيس_هل_رونينج": "supervisord_dependent_startup.supervisord_dependent_startup.SupervisorProcessStates.is_running",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرتش_فور_إعداد_ملف": "supervisord_dependent_startup.supervisord_dependent_startup.search_for_config_file",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_بارس_إعداد": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.parse_config",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_جلب_سيرفيك": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.get_service",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_جلب_سيرفيك_نص": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.get_service_str",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_جلب_مرتب_سيرفيسيس_قائمة": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.get_sorted_services_list",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_حدّث_إعداد_جراوبس": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.update_config_groups",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_حدّث_حالة_يفينت": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.update_state_event",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_حدّث_سيفيسيس_معلومات": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.update_sevices_info",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_سجل_سيرفيسيس_قائمة": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.log_services_list",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_سيرفيك_انتظار_فور_ساتيسيفيد": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.service_wait_for_satisifed",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_فيريفي_ديبيندينسيس": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.verify_dependencies",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيسيس_هاندلير_هل_سيرفيك_دون": "supervisord_dependent_startup.supervisord_dependent_startup.ServicesHandler.is_service_done",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك": "supervisord_dependent_startup.supervisord_dependent_startup.Service",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_بارس_سيكتيون": "supervisord_dependent_startup.supervisord_dependent_startup.Service.parse_section",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_بروسيس_حالة_حدّث": "supervisord_dependent_startup.supervisord_dependent_startup.Service.process_state_update",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_خيارات": "supervisord_dependent_startup.supervisord_dependent_startup.ServiceOptions",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_خيارات_انتظار_فور_حالة": "supervisord_dependent_startup.supervisord_dependent_startup.ServiceOptions.wait_for_state",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_خيارات_بارس": "supervisord_dependent_startup.supervisord_dependent_startup.ServiceOptions.parse",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_ديبيندس_عند_ديف": "supervisord_dependent_startup.supervisord_dependent_startup.Service.depends_on_diff",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_يملك_بروسيس": "supervisord_dependent_startup.supervisord_dependent_startup.Service.has_process",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_سيرفيك_يملك_ريتشيد_ستاتيس": "supervisord_dependent_startup.supervisord_dependent_startup.Service.has_reached_states",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_شغّل": "supervisord_dependent_startup.supervisord_dependent_startup.run",
    "سوبيرفيسورد_ديبيندينت_ستارتوب_سوبيرفيسورد_ديبيندينت_ستارتوب_مين": "supervisord_dependent_startup.supervisord_dependent_startup.main",
}

SUPERVISORD_DEPENDENT_STARTUP_CONSTS = {
}

IMPORT_MODULES = ['supervisord_dependent_startup', 'supervisord_dependent_startup.supervisord_dependent_startup']
IMPORT_CHECK = r"(?<![\w.])(?:supervisord_dependent_startup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPERVISORD_DEPENDENT_STARTUP_HELP = [
    "# supervisord_dependent_startup - مكتبة supervisord_dependent_startup للغة APL",
]

_SUPERVISORD_DEPENDENT_STARTUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _supervisord_dependent_startup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPERVISORD_DEPENDENT_STARTUP_CONSTS:
        return SUPERVISORD_DEPENDENT_STARTUP_CONSTS[word]
    if word in SUPERVISORD_DEPENDENT_STARTUP_FUNCS:
        return SUPERVISORD_DEPENDENT_STARTUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPERVISORD_DEPENDENT_STARTUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPERVISORD_DEPENDENT_STARTUP_TOKEN.sub(_supervisord_dependent_startup_replace, text)
