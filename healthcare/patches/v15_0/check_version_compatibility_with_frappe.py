import click

import frappe


def execute():
	frappe_v = frappe.get_attr("frappe" + ".__version__")
	healthcare_v = frappe.get_attr("healthcare" + ".__version__")

	WIKI_URL = "https://github.com/frappe/health/wiki/changes-to-branching-and-versioning"

	# The `develop` branch tracks the latest major version of Frappe/ERPNext.
	# Show a clear error when users try to run it on older framework versions.
	if healthcare_v.startswith("15") and frappe_v.startswith("14"):
		message = f"""
			The `develop` branch of Marley Health is not compatible with Frappe & ERPNext `version-14`.
			Since you are using ERPNext/Frappe `version-14`, please switch Marley Health app's branch to `version-14` and then proceed with the update.\n\t
			You can switch the branch by following the steps mentioned here: {WIKI_URL}
		"""
		click.secho(message, fg="red")
		frappe.throw(message)  # nosemgrep

	if healthcare_v.startswith("16") and frappe_v.startswith("15"):
		message = f"""
			The `develop` branch of Marley Health is not compatible with Frappe & ERPNext `version-15`.
			Since you are using ERPNext/Frappe `version-15`, please switch Marley Health app's branch to `version-15` and then proceed with the update.\n\t
			You can switch the branch by following the steps mentioned here: {WIKI_URL}
		"""
		click.secho(message, fg="red")
		frappe.throw(message)  # nosemgrep
