import os
import sys
from setuptools import setup, find_namespace_packages
from fnmatch import fnmatchcase
from distutils.util import convert_path

standard_exclude = ('*.pyc', '*~', '.*', '*.bak', '*.swp*')
standard_exclude_directories = ('.*', 'CVS', '_darcs', './build', './dist', 'EGG-INFO', '*.egg-info')

def find_package_data(where='.', package='', exclude=standard_exclude, exclude_directories=standard_exclude_directories):
    out = {}
    stack = [(convert_path(where), '', package)]
    while stack:
        where, prefix, package = stack.pop(0)
        for name in os.listdir(where):
            fn = os.path.join(where, name)
            if os.path.isdir(fn):
                bad_name = False
                for pattern in exclude_directories:
                    if (fnmatchcase(name, pattern)
                        or fn.lower() == pattern.lower()):
                        bad_name = True
                        break
                if bad_name:
                    continue
                if os.path.isfile(os.path.join(fn, '__init__.py')):
                    if not package:
                        new_package = name
                    else:
                        new_package = package + '.' + name
                        stack.append((fn, '', new_package))
                else:
                    stack.append((fn, prefix + name + '/', package))
            else:
                bad_name = False
                for pattern in exclude:
                    if (fnmatchcase(name, pattern)
                        or fn.lower() == pattern.lower()):
                        bad_name = True
                        break
                if bad_name:
                    continue
                out.setdefault(package, []).append(prefix+name)
    return out

setup(name='docassemble.MLHDivorceAndCustody',
      version='2.1.5',
      description=('Michigan divorce and child support tools'),
      long_description='# docassemble.MLHDivorceAndCustody\r\n\r\nMichigan divorce and custody tools\r\n\r\n## Authors:\r\nMichigan Legal Help\r\nLemma Legal\r\n\r\n## Changelog:\r\n* 12/29/26 2.1.5 make marriage.other_pp and .mobile_home exceptions fixable; cover more scenarios for those and .accounts\r\n* 12/28/26 2.1.4 make marriage.accounts exception fixable\r\n* 12/16/26 2.1.3 improve review screen logic to avoid exceptions and fix bug\r\n* 12/11/26 2.1.2 update divorce complaint and counterclaim forms to add full captions; fix review screen typos\r\n* 12/9/26  2.1.1 update MC21 template to share with name change tool; remove "depends on" to fix pa_supplemental_security exceptions\r\n* 11/25/26 2.1.0 update divorce instructions; fix issue of getting stuck on download screen; revamp past case collection to allow foreign and tribal cases; update survey method; various changes related to custody complaint tool work\r\n* 8/19/26  2.0.9 allow changing answer on whether there\'s real property during gathering process\r\n* 8/17/26  2.0.8 fix bug introduced by 2.0.7 with real property flow\r\n* 8/14/26  2.0.7 minor updates to Divorce Answer property guidance, interview language and order, and instruction language; changes to Important Reminders; add more parentage revocation guidance\r\n* 8/3/26   2.0.6 fix "marriage.pension_retirement_accounts_keep_own" being called when undefined\r\n* 7/31/26  2.0.5 minor review screen edits to address "exceptions"\r\n* 7/30/26  2.0.4 small fixes for answer tool when someone\'s pregnant but no kids\r\n* 7/30/26  2.0.3 fix Verified Statement income code error when user is not plaintiff\r\n* 7/24/26  2.0.2 address error with "marriage.pension_retirement_accounts_keep_own" being undefined; update SSN explanation\r\n* 7/23/26  2.0.1 Fix "childen" typo causing errors\r\n* 7/21/26  2.0.0 Launch divorce answer tool; update venue logic and other changes for existing tools\r\n* 7/9/26   1.1.2 add on-screen workaround when stuck on document generation page\r\n* 6/16/26  1.1.1 fix previous last name/maiden name logic; edit spousal support response options; update heading level styling\r\n* 4/30/26  1.1.0 multiple changes to wording and order of questions; fix some bugs; add testable but incomplete divorce answer\r\n* 4/10/26  1.0.3 fix small font on form; fix & standardize Ottawa case initiation form reference; fix child support calculator link; update title of tool\r\n* 4/6/26   1.0.2 patch Ottawa County court selection issue; fix minor code typos\r\n* 4/1/26   1.0.1 fix issue with children not displaying in complaint #7\r\n* 3/31/26  1.0.0 initial launch of divorce complaint and judgment of divorce tools',
      long_description_content_type='text/markdown',
      author='Michigan Legal Help',
      author_email='ekressmiller@lsscm.org',
      license='MIT',
      url='https://michiganlegalhelp.org/resources/divorce',
      packages=find_namespace_packages(),
      install_requires=[],
      zip_safe=False,
      package_data=find_package_data(where='docassemble/MLHDivorceAndCustody/', package='docassemble.MLHDivorceAndCustody'),
     )
