"""Rule catalogue: structural drafting prompts, not legal determinations."""

TEMPLATES = {'notice-intention-to-sue': {'title': 'Notice of intention to sue',
                             'description': 'A pre-action letter setting out the grievance and a '
                                            'proposed opportunity to resolve it.',
                             'fields': ['recipient',
                                        'client',
                                        'facts',
                                        'complaint',
                                        'demand',
                                        'response details',
                                        'date',
                                        'signature',
                                        'reference']},
 'plaint': {'title': 'Ordinary plaint',
            'description': 'The initiating pleading in the ordinary civil suit example.',
            'fields': ['court',
                       'case number',
                       'plaintiff',
                       'defendant',
                       'parties',
                       'claim',
                       'facts',
                       'jurisdiction',
                       'relief',
                       'date',
                       'signature',
                       'filing address',
                       'plaintiff description',
                       'plaintiff address',
                       'defendant description',
                       'defendant address',
                       'transaction or background',
                       'obligation or duty',
                       'breach or wrongful act',
                       'loss and damage',
                       'demand or notice']},
 'plaint-evidence': {'title': 'Plaintiff evidence and lists',
                     'description': 'The ordinary plaint example accompanies a summary of evidence '
                                    'and lists of documents, witnesses and authorities.',
                     'fields': ['court',
                                'case number',
                                'plaintiff',
                                'defendant',
                                'summary of evidence',
                                'documents',
                                'witnesses',
                                'authorities',
                                'date',
                                'signature',
                                'filing address']},
 'summons-defence': {'title': 'Summons to file defence',
                     'description': 'The court-issued ordinary summons accompanying the plaint.',
                     'fields': ['court',
                                'case number',
                                'plaintiff',
                                'defendant',
                                'recipient',
                                'claim',
                                'response deadline',
                                'consequence',
                                'court seal']},
 'summary-plaint': {'title': 'Plaint under summary procedure',
                    'description': 'The source example seeks a liquidated loan debt using summary '
                                   'procedure.',
                    'fields': ['court',
                               'case number',
                               'plaintiff',
                               'defendant',
                               'parties',
                               'claim',
                               'facts',
                               'jurisdiction',
                               'relief',
                               'date',
                               'signature',
                               'filing address',
                               'summary procedure basis',
                               'agreement details',
                               'advance or performance',
                               'repayment terms and due date',
                               'default and demands',
                               'payments and balance calculation']},
 'verifying-affidavit': {'title': 'Affidavit verifying summary plaint',
                         'description': 'The source provides an affidavit verifying the '
                                        'summary-suit loan claim.',
                         'fields': ['court',
                                    'case number',
                                    'deponent',
                                    'capacity',
                                    'claim',
                                    'verification',
                                    'jurat',
                                    'commissioner',
                                    'claim annexures',
                                    'information sources',
                                    'filing address']},
 'summary-evidence': {'title': 'Summary suit evidence and lists',
                      'description': 'The summary-suit example includes a concise evidence summary '
                                     'and lists.',
                      'fields': ['court',
                                 'case number',
                                 'plaintiff',
                                 'defendant',
                                 'summary of evidence',
                                 'documents',
                                 'witnesses',
                                 'authorities',
                                 'date',
                                 'signature',
                                 'filing address']},
 'summary-summons': {'title': 'Summons in summary suit',
                     'description': 'Special court-issued summons requiring a response to a '
                                    'summary claim.',
                     'fields': ['court',
                                'case number',
                                'plaintiff',
                                'defendant',
                                'recipient',
                                'claim',
                                'response deadline',
                                'consequence',
                                'court seal']},
 'affidavit-service': {'title': 'Affidavit of service',
                       'description': 'The source records service of a hearing notice and '
                                      'application by a process server.',
                       'fields': ['court',
                                  'case number',
                                  'deponent',
                                  'capacity',
                                  'documents served',
                                  'recipient',
                                  'service date',
                                  'service place',
                                  'method',
                                  'jurat',
                                  'commissioner',
                                  'date process received',
                                  'service response and witnesses',
                                  'service annexures',
                                  'filing address']},
 'defence': {'title': 'Written statement of defence',
             'description': 'The defendant’s response to the ordinary plaint.',
             'fields': ['court',
                        'case number',
                        'plaintiff',
                        'defendant',
                        'response to allegations',
                        'defence facts',
                        'relief',
                        'date',
                        'signature',
                        'filing address',
                        'defence particulars',
                        'defence documents']},
 'defence-evidence': {'title': 'Defendant evidence and lists',
                      'description': 'The defence example includes an evidence summary and lists.',
                      'fields': ['court',
                                 'case number',
                                 'plaintiff',
                                 'defendant',
                                 'summary of evidence',
                                 'documents',
                                 'witnesses',
                                 'authorities',
                                 'date',
                                 'signature',
                                 'filing address']},
 'hearing-notice': {'title': 'Hearing notice',
                    'description': 'Notice of a fixed hearing in the court process example.',
                    'fields': ['court',
                               'case number',
                               'recipient',
                               'hearing date',
                               'hearing time',
                               'hearing place',
                               'consequence',
                               'court seal']},
 'substituted-service-motion': {'title': 'Chamber summons for substituted service',
                                'description': 'The source uses an ex parte chamber summons to '
                                               'seek substituted service.',
                                'fields': ['court',
                                           'case number',
                                           'applicant',
                                           'respondent',
                                           'orders sought',
                                           'grounds',
                                           'supporting affidavit',
                                           'date',
                                           'signature',
                                           'hearing details',
                                           'related suit',
                                           'procedural basis',
                                           'filing address']},
 'failed-service-affidavit': {'title': 'Affidavit supporting substituted service',
                              'description': 'The source labels this an affidavit of service but '
                                             'describes unsuccessful personal service.',
                              'fields': ['court',
                                         'case number',
                                         'deponent',
                                         'capacity',
                                         'documents served',
                                         'recipient',
                                         'attempts',
                                         'proposed method',
                                         'jurat',
                                         'commissioner',
                                         'service enquiries',
                                         'attempt records',
                                         'filing address']},
 'originating-summons': {'title': 'Originating summons for mortgage questions',
                         'description': 'The source illustrates questions concerning an equitable '
                                        'mortgage and foreclosure or sale.',
                         'fields': ['court',
                                    'case number',
                                    'plaintiff',
                                    'defendant',
                                    'property',
                                    'interest',
                                    'questions',
                                    'relief',
                                    'supporting affidavit',
                                    'court seal',
                                    'hearing details']},
 'leave-defend-motion': {'title': 'Motion for leave to appear and defend',
                         'description': 'The summary-suit defendant seeks leave to defend.',
                         'fields': ['court',
                                    'case number',
                                    'applicant',
                                    'respondent',
                                    'orders sought',
                                    'grounds',
                                    'supporting affidavit',
                                    'date',
                                    'signature',
                                    'hearing details',
                                    'related suit',
                                    'procedural basis',
                                    'filing address']},
 'leave-defend-affidavit': {'title': 'Affidavit supporting leave to defend',
                            'description': 'The source supports the application with the '
                                           'defendant’s account and draft defence.',
                            'fields': ['court',
                                       'case number',
                                       'deponent',
                                       'capacity',
                                       'service facts',
                                       'defence facts',
                                       'annexures',
                                       'jurat',
                                       'commissioner',
                                       'information sources',
                                       'defence evidence',
                                       'filing address']},
 'default-judgment': {'title': 'Application for judgment in summary suit',
                      'description': 'The plaintiff’s example requests judgment after failure to '
                                     'seek leave to defend.',
                      'fields': ['court',
                                 'case number',
                                 'plaintiff',
                                 'defendant',
                                 'service date',
                                 'proof of service',
                                 'default',
                                 'relief',
                                 'date',
                                 'signature',
                                 'served process',
                                 'deadline calculation',
                                 'legal basis',
                                 'filing address']},
 'set-aside-motion': {'title': 'Motion to set aside default judgment',
                      'description': 'The source seeks to set aside summary judgment, permit a '
                                     'defence and address execution.',
                      'fields': ['court',
                                 'case number',
                                 'applicant',
                                 'respondent',
                                 'judgment details',
                                 'orders sought',
                                 'grounds',
                                 'supporting affidavit',
                                 'date',
                                 'signature',
                                 'hearing details',
                                 'related suit',
                                 'procedural basis',
                                 'filing address']},
 'set-aside-affidavit': {'title': 'Affidavit supporting setting aside default judgment',
                         'description': 'The source describes alleged non-service, discovery of '
                                        'execution and a proposed defence.',
                         'fields': ['court',
                                    'case number',
                                    'deponent',
                                    'capacity',
                                    'judgment details',
                                    'service facts',
                                    'defence facts',
                                    'annexures',
                                    'jurat',
                                    'commissioner',
                                    'discovery details',
                                    'steps and delay',
                                    'filing address']},
 'reinstatement-motion': {'title': 'Motion to reinstate a dismissed suit',
                          'description': 'The example seeks to set aside dismissal for '
                                         'non-appearance and restore the suit.',
                          'fields': ['court',
                                     'case number',
                                     'applicant',
                                     'respondent',
                                     'dismissal details',
                                     'orders sought',
                                     'grounds',
                                     'supporting affidavit',
                                     'date',
                                     'signature',
                                     'hearing details',
                                     'related suit',
                                     'procedural basis',
                                     'filing address']},
 'reinstatement-affidavit': {'title': 'Affidavit supporting reinstatement',
                             'description': 'The source illustrates counsel explaining a missed '
                                            'hearing and the resulting dismissal.',
                             'fields': ['court',
                                        'case number',
                                        'deponent',
                                        'capacity',
                                        'dismissal details',
                                        'hearing date',
                                        'reason for absence',
                                        'timeline',
                                        'jurat',
                                        'commissioner',
                                        'supporting sources',
                                        'steps and delay',
                                        'filing address']},
 'land-witness-statement': {'title': 'Plaintiff witness statement: land dispute',
                            'description': 'An anonymised structural illustration of a plaintiff '
                                           'witness statement in a land dispute, including a '
                                           'translation certificate.',
                            'fields': ['court',
                                       'case number',
                                       'plaintiff',
                                       'defendant',
                                       'witness',
                                       'witness address',
                                       'witness capacity',
                                       'witness background',
                                       'parties relationship',
                                       'family background',
                                       'earlier history',
                                       'land origins',
                                       'occupation and use',
                                       'customary practices',
                                       'boundaries',
                                       'subsequent occupation',
                                       'family movements',
                                       'management and succession',
                                       'later events',
                                       'alleged interference',
                                       'report and mediation',
                                       'settlement account',
                                       'later dispute',
                                       'present use',
                                       'witness position',
                                       'truth statement',
                                       'jurat',
                                       'commissioner',
                                       'filing address',
                                       'translator',
                                       'translation certificate']},
 'land-neighbour-witness': {'title': 'Plaintiff witness statement: neighbouring landholder',
                            'description': 'A neighbouring witness describes knowledge of land '
                                           'occupation, boundaries and a later dispute.',
                            'fields': ['court',
                                       'case number',
                                       'plaintiff',
                                       'defendant',
                                       'witness',
                                       'witness address',
                                       'witness capacity',
                                       'witness background',
                                       'parties relationship',
                                       'family background',
                                       'earlier history',
                                       'land origins',
                                       'occupation and use',
                                       'customary practices',
                                       'boundaries',
                                       'subsequent occupation',
                                       'family movements',
                                       'management and succession',
                                       'later events',
                                       'alleged interference',
                                       'report and mediation',
                                       'settlement account',
                                       'later dispute',
                                       'present use',
                                       'witness position',
                                       'truth statement',
                                       'jurat',
                                       'commissioner',
                                       'filing address',
                                       'translator',
                                       'translation certificate']},
 'land-community-witness': {'title': 'Plaintiff witness statement: community leader',
                            'description': 'A community witness describes a land dispute, '
                                           'mediation and knowledge of the property.',
                            'fields': ['court',
                                       'case number',
                                       'plaintiff',
                                       'defendant',
                                       'witness',
                                       'witness address',
                                       'witness capacity',
                                       'witness background',
                                       'parties relationship',
                                       'family background',
                                       'earlier history',
                                       'land origins',
                                       'occupation and use',
                                       'customary practices',
                                       'boundaries',
                                       'subsequent occupation',
                                       'family movements',
                                       'management and succession',
                                       'later events',
                                       'alleged interference',
                                       'report and mediation',
                                       'settlement account',
                                       'later dispute',
                                       'present use',
                                       'witness position',
                                       'truth statement',
                                       'jurat',
                                       'commissioner',
                                       'filing address',
                                       'translator',
                                       'translation certificate']},
 'chattel-originating-summons': {'title': 'Originating summons: chattel mortgage',
                                 'description': 'A chattel mortgage originating summons seeking '
                                                'determination of foreclosure, sale and possession '
                                                'questions.',
                                 'fields': ['court',
                                            'case number',
                                            'plaintiff',
                                            'defendant',
                                            'transaction',
                                            'procedural basis',
                                            'plaintiff address',
                                            'mortgage interest',
                                            'foreclosure question',
                                            'principal facility',
                                            'insurance facility',
                                            'security particulars',
                                            'alleged default',
                                            'claimed balance',
                                            'sale question',
                                            'possession question',
                                            'hearing details',
                                            'date',
                                            'signature',
                                            'registry details',
                                            'court seal',
                                            'filing address']},
 'chattel-supporting-affidavit': {'title': 'Supporting affidavit: chattel mortgage',
                                  'description': 'An affidavit supporting a chattel mortgage '
                                                 'originating summons and identifying numbered '
                                                 'annexures.',
                                  'fields': ['court',
                                             'case number',
                                             'plaintiff',
                                             'defendant',
                                             'deponent',
                                             'deponent address',
                                             'deponent capacity',
                                             'principal facility',
                                             'principal records',
                                             'principal annexures',
                                             'insurance facility',
                                             'insurance records',
                                             'insurance annexures',
                                             'security particulars',
                                             'security record',
                                             'security annexure',
                                             'alleged default',
                                             'demand details',
                                             'demand annexures',
                                             'insurance balance',
                                             'insurance statement annexure',
                                             'principal balance',
                                             'principal statement annexure',
                                             'claimed balance',
                                             'possession facts',
                                             'entitlement facts',
                                             'adviser',
                                             'questions',
                                             'procedure advice',
                                             'grounds',
                                             'jurat',
                                             'commissioner',
                                             'filing address']},
 'family-investment-plaint': {'title': 'Plaint: family investment dispute',
                              'description': 'A claim concerning contributions to property '
                                             'ventures and alleged exclusion.',
                              'fields': ['court',
                                         'case number',
                                         'plaintiffs',
                                         'defendant',
                                         'plaintiff details',
                                         'service address',
                                         'defendant details',
                                         'service arrangements',
                                         'claim',
                                         'relationship and background',
                                         'rental understanding',
                                         'recreation understanding',
                                         'farm arrangement',
                                         'transfers and amounts',
                                         'alleged exclusion and diversion',
                                         'supporting records',
                                         'loss and damages',
                                         'notice details',
                                         'jurisdiction',
                                         'principal relief',
                                         'interest',
                                         'general damages',
                                         'costs',
                                         'other relief',
                                         'place and date',
                                         'filing details']},
 'family-investment-evidence': {'title': 'Summary of evidence: family investment dispute',
                                'description': 'A summary of proposed evidence, documents, '
                                               'witnesses and authorities for a property '
                                               'investment dispute.',
                                'fields': ['court',
                                           'case number',
                                           'plaintiffs',
                                           'defendant',
                                           'evidence summary',
                                           'disputed conduct',
                                           'agreement',
                                           'transfers and statements',
                                           'photographs or other records',
                                           'additional documents',
                                           'witnesses',
                                           'other witnesses',
                                           'authorities',
                                           'place and date',
                                           'filing details']},
 'disability-compensation-plaint': {'title': 'Plaint: disability compensation',
                                    'description': 'A compensation claim concerning '
                                                   'service-related disability assessments and '
                                                   'allowances.',
                                    'fields': ['court',
                                               'case number',
                                               'plaintiffs',
                                               'defendant',
                                               'plaintiff descriptions',
                                               'service address',
                                               'defendant description',
                                               'defendant service address',
                                               'claim',
                                               'service and retirement',
                                               'first plaintiff injury',
                                               'second plaintiff injury',
                                               'disability assessments',
                                               'service and medical records',
                                               'payments and allowances',
                                               'complaint about assessment',
                                               'correspondence',
                                               'loss and consequences',
                                               'timing facts',
                                               'notice details',
                                               'jurisdiction',
                                               'declarations',
                                               'compensation relief',
                                               'review or allowance relief',
                                               'general damages',
                                               'interest',
                                               'costs and other relief',
                                               'place and date',
                                               'filing details']},
 'vehicle-dispute-defence': {'title': 'Defence: vehicle purchase dispute',
                             'description': 'A defendant’s response concerning a vehicle purchase, '
                                            'alleged default and possession.',
                             'fields': ['court',
                                        'case number',
                                        'plaintiff',
                                        'defendant',
                                        'defendant service address',
                                        'preliminary matters',
                                        'preliminary particulars',
                                        'response to claim',
                                        'plaint paragraph references',
                                        'vehicle transaction',
                                        'purchase terms and deposit',
                                        'payments and alleged default',
                                        'return and subsequent purchase',
                                        'payment and possession',
                                        'supporting documents',
                                        'remaining paragraphs',
                                        'remaining responses',
                                        'loss response',
                                        'jurisdiction response',
                                        'relief',
                                        'place and date',
                                        'filing details']},
 'vehicle-dispute-reply': {'title': 'Reply: vehicle purchase dispute',
                           'description': 'A plaintiff’s reply addressing new matters in a vehicle '
                                          'dispute defence.',
                           'fields': ['court',
                                      'case number',
                                      'plaintiff',
                                      'defendant',
                                      'defence paragraph references',
                                      'initial responses',
                                      'guarantor response',
                                      'deposit and purchase terms',
                                      'response to alleged payments',
                                      'response to claimed authority',
                                      'possession paragraph',
                                      'possession response',
                                      'remaining responses',
                                      'relief',
                                      'place and date',
                                      'filing details']},
 'loan-dispute-plaint': {'title': 'Plaint: disputed loan balance',
                         'description': 'A borrower’s claim concerning an alleged loan balance, '
                                        'interest and security.',
                         'fields': ['court',
                                    'case number',
                                    'plaintiff',
                                    'defendant',
                                    'plaintiff details',
                                    'plaintiff service address',
                                    'defendant details',
                                    'defendant service address',
                                    'claim',
                                    'loan agreement',
                                    'security and guarantor',
                                    'repayment terms',
                                    'repayments',
                                    'agreement annexure',
                                    'restructuring request',
                                    'reason for request',
                                    'request annexure',
                                    'demand',
                                    'demand annexure',
                                    'statement request',
                                    'response to request',
                                    'correspondence annexure',
                                    'contested balance',
                                    'interest allegation',
                                    'statement allegation',
                                    'default allegation',
                                    'loss',
                                    'notice details',
                                    'jurisdiction',
                                    'declaration or finding',
                                    'balance relief',
                                    'interest relief',
                                    'statement relief',
                                    'security relief',
                                    'damages and costs',
                                    'place and date',
                                    'signature capacity',
                                    'filing details']},
 'vehicle-dispute-evidence': {'title': 'Summary of evidence: vehicle purchase dispute',
                              'description': 'A plaintiff’s proposed evidence, witnesses, '
                                             'documents and authorities in a vehicle purchase '
                                             'dispute.',
                              'fields': ['court',
                                         'case number',
                                         'plaintiff',
                                         'defendant',
                                         'evidence summary',
                                         'principal witness',
                                         'other witnesses',
                                         'purchase agreement',
                                         'payment receipts',
                                         'vehicle photographs',
                                         'demand notice',
                                         'police reference',
                                         'other documents',
                                         'authorities',
                                         'place and date',
                                         'filing details']},
 'wrongful-arrest-plaint': {'title': 'Plaint: alleged wrongful arrest and detention',
                            'description': 'A claim for damages arising from alleged wrongful '
                                           'arrest and detention.',
                            'fields': ['court',
                                       'case number',
                                       'plaintiff',
                                       'defendant',
                                       'plaintiff description',
                                       'plaintiff service address',
                                       'defendant description',
                                       'defendant service address',
                                       'claim',
                                       'employment history',
                                       'employment dispute background',
                                       'resignation correspondence',
                                       'requested repayment and payments',
                                       'handover',
                                       'employment and payment records',
                                       'invitation and attendance',
                                       'arrest and detention',
                                       'release circumstances',
                                       'detention records',
                                       'liability and responsibility',
                                       'loss and damages',
                                       'notice details',
                                       'jurisdiction',
                                       'aggravated or punitive damages',
                                       'general damages',
                                       'interest',
                                       'costs and other relief',
                                       'place and date',
                                       'filing details']},
 'land-sale-specific-performance': {'title': 'Plaint: land sale and specific performance',
                                    'description': 'A land purchaser’s claim concerning an alleged '
                                                   'breach of a sale agreement and a mortgage on '
                                                   'the title.',
                                    'fields': ['court',
                                               'case number',
                                               'plaintiff',
                                               'defendant',
                                               'plaintiff description',
                                               'plaintiff address',
                                               'defendant description',
                                               'defendant service details',
                                               'claim',
                                               'land and agreement',
                                               'purchase price and deposit',
                                               'balance and completion terms',
                                               'transfer obligations',
                                               'agreement annexures',
                                               'mortgage discovery',
                                               'search annexure',
                                               'variation and mortgage release',
                                               'lender annexure',
                                               'mortgage payment',
                                               'payment annexure',
                                               'completion attempts',
                                               'completion annexure',
                                               'cancellation',
                                               'cancellation annexure',
                                               'breach and readiness',
                                               'additional facts and loss',
                                               'notice details',
                                               'jurisdiction',
                                               'declaration',
                                               'specific performance and title relief',
                                               'damages',
                                               'costs and other relief',
                                               'place and date',
                                               'filing details']},
 'taxi-park-eviction-plaint': {'title': 'Plaint: taxi-park eviction dispute',
                               'description': 'A claim concerning an alleged eviction and '
                                              'relocation of a taxi-park operator.',
                               'fields': ['court',
                                          'case number',
                                          'plaintiff',
                                          'defendant',
                                          'plaintiff description',
                                          'plaintiff service address',
                                          'defendant description',
                                          'defendant service details',
                                          'claim',
                                          'association and purpose',
                                          'management and contractual history',
                                          'meeting invitation',
                                          'relocation directive',
                                          'supporting records',
                                          'consultation complaint',
                                          'ownership and documents',
                                          'site safety concerns',
                                          'stakeholder meeting request',
                                          'request annexure',
                                          'threatened harm',
                                          'special damages and particulars',
                                          'notice details',
                                          'jurisdiction',
                                          'declarations',
                                          'eviction relief',
                                          'special damages',
                                          'general damages',
                                          'costs and other relief',
                                          'place and date',
                                          'filing details']},
 'estate-bank-account-plaint': {'title': 'Plaint: estate bank account information',
                                'description': 'Administrators seek information about and access '
                                               'to a deceased person’s bank account.',
                                'fields': ['court',
                                           'case number',
                                           'plaintiffs',
                                           'deceased',
                                           'defendant',
                                           'plaintiffs description and capacity',
                                           'service address',
                                           'defendant description',
                                           'defendant service details',
                                           'claim',
                                           'letters of administration',
                                           'administration annexure',
                                           'account details',
                                           'initial request and verification',
                                           'first response',
                                           'subsequent request',
                                           'request annexure',
                                           'bank response',
                                           'response annexure',
                                           'follow-up',
                                           'follow-up annexure',
                                           'refusal or failure',
                                           'inconvenience and loss',
                                           'notice details',
                                           'jurisdiction',
                                           'account information or access order',
                                           'general damages',
                                           'punitive or exemplary damages',
                                           'costs and other relief',
                                           'place and date',
                                           'filing details']},
 'property-rates-recovery-plaint': {'title': 'Plaint: recovery of property rates',
                                    'description': 'A local authority seeks recovery of alleged '
                                                   'unpaid property rates and interest.',
                                    'fields': ['court',
                                               'case number',
                                               'plaintiff',
                                               'defendant',
                                               'authority description',
                                               'service address',
                                               'defendant description',
                                               'defendant service details',
                                               'claimed debt and relief',
                                               'authority to levy rates',
                                               'property and ratepayer',
                                               'valuation list entry',
                                               'valuation annexure',
                                               'annual assessments',
                                               'arrears calculation',
                                               'interest calculation and authority',
                                               'demand and response',
                                               'demand annexure',
                                               'additional harm',
                                               'notice details',
                                               'jurisdiction',
                                               'rates and interest relief',
                                               'general or punitive damages',
                                               'costs and other relief',
                                               'place and date',
                                               'filing details']},
 'vehicle-sale-fraud-plaint': {'title': 'Plaint: vehicle sale and alleged fraud',
                               'description': 'A purchaser seeks repayment and damages after a '
                                              'disputed vehicle sale and alleged encumbrance.',
                               'fields': ['court',
                                          'case number',
                                          'plaintiff',
                                          'defendant',
                                          'plaintiff description',
                                          'service address',
                                          'defendant description',
                                          'defendant service details',
                                          'claim',
                                          'offer and price',
                                          'first agreement and deposit',
                                          'first agreement annexure',
                                          'additional payments and agreement',
                                          'second agreement annexure',
                                          'payment instructions',
                                          'final payment and logbook terms',
                                          'request and response',
                                          'search and encumbrance',
                                          'search annexures',
                                          'notice of encumbrance',
                                          'alleged discrepancy',
                                          'logbook annexure',
                                          'business loss',
                                          'termination annexure',
                                          'alleged forged record',
                                          'alleged knowledge of encumbrance',
                                          'other fraud particulars',
                                          'notice details',
                                          'jurisdiction',
                                          'purchase payment recovery',
                                          'business loss claim',
                                          'fraud declaration',
                                          'breach declaration',
                                          'interest',
                                          'general damages',
                                          'costs',
                                          'other relief',
                                          'place and date',
                                          'filing details']},
 'construction-guarantee-plaint': {'title': 'Plaint: construction contract and performance '
                                            'guarantee',
                                   'description': 'A contractor disputes a guarantee demand and '
                                                  'seeks completion and contract relief.',
                                   'fields': ['court',
                                              'case number',
                                              'plaintiff',
                                              'defendant',
                                              'plaintiff description',
                                              'service address',
                                              'defendant description',
                                              'defendant service details',
                                              'claim',
                                              'construction contract',
                                              'contract annexure',
                                              'performance guarantee',
                                              'guarantee annexure',
                                              'guarantee renewals',
                                              'renewal annexures',
                                              'delays and approvals',
                                              'delay annexures',
                                              'extensions',
                                              'extension annexures',
                                              'performance and completion',
                                              'progress annexure',
                                              'guarantee demand',
                                              'demand annexure',
                                              'arbitration clause challenge',
                                              'breach fraud and illegality',
                                              'breach particulars',
                                              'fraud particulars',
                                              'illegality particulars',
                                              'loss',
                                              'jurisdiction',
                                              'breach declaration',
                                              'fraud declaration',
                                              'performance declaration',
                                              'completion certificate order',
                                              'injunction',
                                              'guarantee declaration',
                                              'arbitration declaration',
                                              'contract balance',
                                              'general damages',
                                              'costs',
                                              'place and date',
                                              'filing details']},
 'bank-title-negligence-plaint': {'title': 'Plaint: bank title release and alleged negligence',
                                  'description': 'Borrowers allege failure to release a mortgage '
                                                 'title and seek damages for resulting harm.',
                                  'fields': ['court',
                                             'case number',
                                             'plaintiff',
                                             'defendant',
                                             'plaintiff description',
                                             'service address',
                                             'defendant description',
                                             'defendant service details',
                                             'claim',
                                             'loan and security',
                                             'settlement agreement and payment',
                                             'payment annexures',
                                             'title return request',
                                             'bank response and chronology',
                                             'unreleased title and mortgage',
                                             'duty breach and causation',
                                             'negligence particulars',
                                             'special damages and calculation',
                                             'supporting annexures',
                                             'notice details',
                                             'jurisdiction',
                                             'declarations and orders',
                                             'damages and interest',
                                             'costs and other relief',
                                             'place and date',
                                             'filing details']},
 'mistaken-transfer-plaint': {'title': 'Plaint: mistaken transfer and restitution',
                              'description': 'A payer seeks recovery of a transfer allegedly made '
                                             'to the wrong account.',
                              'fields': ['court',
                                         'case number',
                                         'plaintiff',
                                         'defendant',
                                         'plaintiff description',
                                         'service address',
                                         'defendant description',
                                         'defendant service details',
                                         'claim',
                                         'mistaken transfer',
                                         'transaction annexure',
                                         'intended payment and error',
                                         'payer bank request',
                                         'recipient bank request and response',
                                         'correspondence annexure',
                                         'recipient and signatory communications',
                                         'unjust enrichment facts',
                                         'balance and calculation',
                                         'notice details',
                                         'jurisdiction',
                                         'declarations and orders',
                                         'damages and interest',
                                         'costs and other relief',
                                         'place and date',
                                         'filing details']},
 'title-processing-plaint': {'title': 'Plaint: delayed land title processing',
                             'description': 'A landholder and lender seek title processing or a '
                                            'refund after an alleged delay.',
                             'fields': ['court',
                                        'case number',
                                        'plaintiff',
                                        'defendant',
                                        'plaintiff description',
                                        'service address',
                                        'defendant description',
                                        'defendant service details',
                                        'claim',
                                        'landholder and lender arrangement',
                                        'title processing request',
                                        'request annexure',
                                        'requirements and timeline',
                                        'response annexure',
                                        'payment for processing',
                                        'delay and demands',
                                        'demand annexures',
                                        'loss and causation',
                                        'alternative remedies',
                                        'notice details',
                                        'jurisdiction',
                                        'declarations and orders',
                                        'damages and interest',
                                        'costs and other relief',
                                        'place and date',
                                        'filing details']},
 'truck-hire-guarantee-plaint': {'title': 'Plaint: truck hire arrears and guarantee',
                                 'description': 'A truck owner claims hire arrears and damages '
                                                'against a hirer and alleged guarantor.',
                                 'fields': ['court',
                                            'case number',
                                            'plaintiff',
                                            'defendant',
                                            'plaintiff description',
                                            'service address',
                                            'defendant description',
                                            'defendant service details',
                                            'claim',
                                            'hire agreement and vehicle',
                                            'agreement annexure',
                                            'payment and maintenance terms',
                                            'hire period',
                                            'default and arrears calculation',
                                            'acknowledgment annexure',
                                            'guarantee and liability',
                                            'vehicle condition on return',
                                            'photographs annexure',
                                            'additional loss',
                                            'notice details',
                                            'jurisdiction',
                                            'declarations and orders',
                                            'damages and interest',
                                            'costs and other relief',
                                            'place and date',
                                            'filing details']},
 'dishonoured-cheque-summary-plaint': {'title': 'Summary plaint: loan and dishonoured cheque',
                                       'description': 'A lender seeks recovery of an alleged loan '
                                                      'supported by a dishonoured cheque.',
                                       'fields': ['court',
                                                  'case number',
                                                  'plaintiff',
                                                  'defendant',
                                                  'plaintiff description',
                                                  'service address',
                                                  'defendant description',
                                                  'defendant service details',
                                                  'claim',
                                                  'loan advance and terms',
                                                  'cheque and terms',
                                                  'cheque annexure',
                                                  'presentation and dishonour',
                                                  'dishonour annexure',
                                                  'payments and balance calculation',
                                                  'demand and response',
                                                  'summary procedure basis',
                                                  'notice details',
                                                  'jurisdiction',
                                                  'declarations and orders',
                                                  'damages and interest',
                                                  'costs and other relief',
                                                  'place and date',
                                                  'filing details']},
 'coerced-vehicle-transfer-plaint': {'title': 'Plaint: recovery of vehicle after alleged duress',
                                     'description': 'A vehicle owner seeks possession after an '
                                                    'allegedly coerced transfer.',
                                     'fields': ['court',
                                                'case number',
                                                'plaintiff',
                                                'defendant',
                                                'plaintiff description',
                                                'service address',
                                                'defendant description',
                                                'defendant service details',
                                                'claim',
                                                'ownership and vehicle',
                                                'transaction and detention background',
                                                'coercion and transfer',
                                                'duress and fraud particulars',
                                                'complaints and registration proceedings',
                                                'order and registration annexures',
                                                'possession and recovery attempts',
                                                'loss and vehicle valuation',
                                                'notice details',
                                                'jurisdiction',
                                                'declarations and orders',
                                                'damages and interest',
                                                'costs and other relief',
                                                'place and date',
                                                'filing details']}}


TEMPLATES['employment-reference-defamation-plaint'] = {
    'title': 'Plaint: employment reference defamation',
    'description': 'A claim concerning allegedly defamatory statements in an employment reference or vetting process.',
    'fields': ['court', 'case number', 'plaintiff', 'defendants', 'plaintiff description', 'service address', 'defendant descriptions', 'defendant service', 'claim', 'employment history', 'resignation and new position', 'relevant vetting or reference process', 'publication circumstances', 'words complained of', 'alleged meaning', 'recipients and manner', 'falsity and defamatory basis', 'particulars', 'causation and reputational harm', 'special damages and calculation', 'notice details', 'jurisdiction', 'declarations', 'special damages', 'other damages', 'injunction or other orders', 'interest and costs', 'place and date', 'filing details']}

TEMPLATES['utility-billing-detention-plaint'] = {
    'title': 'Plaint: utility billing and alleged detention',
    'description': 'A multiparty claim concerning disputed utility demands and alleged detention and related wrongs.',
    'fields': ['court', 'case number', 'plaintiffs', 'defendants', 'plaintiff descriptions', 'service address', 'defendant descriptions', 'defendant service', 'claim', 'utility and premises background', 'first demand and supporting bills', 'first alleged detention and payment', 'subsequent demand', 'subsequent alleged detention and payment', 'trespass particulars', 'defamation particulars', 'liability particulars', 'injury and loss', 'special damages particulars', 'notice details', 'jurisdiction', 'declarations', 'compensation and damages', 'injunction or other orders', 'interest and costs', 'place and date', 'filing details']}

TEMPLATES['conditional-offer-employment-defence'] = {
    'title': 'Defence: withdrawal of conditional employment offer',
    'description': 'A response to a claim following withdrawal of a conditional employment offer.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'general response', 'admissions and service address', 'preliminary objections', 'response to relief claimed', 'plaint paragraphs', 'offer and role', 'conditions and contract requirement', 'acceptance', 'reference and withdrawal', 'communications and records', 'paragraph specific responses', 'contract formation position', 'causation and loss response', 'notice response', 'jurisdiction response', 'relief and costs', 'place and date', 'filing details']}

TEMPLATES['project-funds-mismanagement-defence'] = {
    'title': 'Defence: alleged project-fund mismanagement',
    'description': 'A project director responds to allegations of project losses and mismanagement.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'general response', 'admissions and service address', 'response to relief', 'plaint paragraphs', 'role and project history', 'grant and project phases', 'employment termination and related proceedings', 'response to mismanagement', 'procurement process and approvals', 'payments and oversight', 'audit objections and earlier audits', 'other participants and responsibility', 'response to special loss', 'remaining paragraph responses', 'relief and costs', 'place and date', 'filing details']}

TEMPLATES['fatal-road-accident-dependency-plaint'] = {
    'title': 'Plaint: fatal road accident and dependency',
    'description': 'A claim for negligence, dependency and funeral expenses following a fatal road accident.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'plaintiff description and capacity', 'service address', 'defendant description', 'defendant service', 'claim', 'deceased background', 'journey and collision', 'driver and employment', 'injury and death', 'accident records and annexures', 'vicarious liability', 'negligence particulars', 'income and contributions', 'dependants and relationships', 'dependency and other loss', 'special damages particulars', 'notice details', 'jurisdiction', 'declarations', 'special damages', 'general damages', 'interest and costs', 'other relief', 'place and date', 'filing details']}

TEMPLATES['insurance-premium-summary-plaint'] = {
    'title': 'Summary plaint: unpaid insurance premium',
    'description': 'A claim for an outstanding insurance premium and associated charges.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'procedural basis', 'plaintiff description', 'service address', 'defendant description', 'defendant service', 'claim', 'policy and period', 'policy annexure', 'premium and charges', 'debit note annexure', 'payments and balance', 'statement annexure', 'demand and response', 'notice details', 'jurisdiction', 'outstanding sum', 'interest', 'costs', 'place and date', 'filing details']}

TEMPLATES['summary-suit-default-application'] = {
    'title': 'Application for default judgment in a summary suit',
    'description': 'An application following default in a summary suit, with service and deadline particulars.',
    'fields': ['court', 'case number', 'plaintiff', 'defendants', 'target defendants', 'service details', 'service affidavit reference', 'required step', 'deadline', 'default and record search', 'principal sum or other permitted relief', 'costs', 'other relief, if properly claimed', 'place and date', 'signature capacity', 'filing details']}

TEMPLATES['unpaid-vehicle-sale-price-plaint'] = {
    'title': 'Plaint: unpaid motor vehicle sale price',
    'description': 'A seller claims an unpaid vehicle sale balance and alternative relief.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'plaintiff details', 'plaintiff service', 'defendant details', 'defendant service', 'claim', 'sale agreement and vehicle', 'price and initial payment', 'payment deadline', 'later payments and balance', 'demands and notice', 'notice annexure', 'breach and interest', 'loss', 'alternative remedy basis', 'jurisdiction', 'balance and interest', 'alternative relief', 'damages', 'costs', 'other relief', 'place and date', 'signature capacity', 'filing details']}

TEMPLATES['mortgage-sale-notice-plaint'] = {
    'title': 'Plaint: challenge to a proposed mortgage sale',
    'description': 'A borrower challenges a proposed sale of mortgaged property and disputes the account.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'plaintiff details', 'plaintiff service', 'defendant details', 'defendant service', 'claim', 'loan offer and terms', 'loan annexure', 'security description and interest', 'payments and account', 'payment annexures', 'proposed sale and advertisement', 'advertisement annexure', 'notice and service allegations', 'disputed balance and redemption', 'anticipated loss', 'jurisdiction', 'notice before action', 'declaration', 'injunction or other relief', 'damages', 'costs and interest', 'further relief', 'place and date', 'filing details']}

TEMPLATES['unpaid-parts-summary-plaint'] = {
    'title': 'Summary plaint: unpaid price of vehicle parts',
    'description': 'A seller seeks the unpaid price of a vehicle part supplied to a buyer.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'procedural basis', 'plaintiff details', 'service address', 'defendant details', 'defendant service', 'liquidated claim', 'sale and goods', 'agreed price and payment terms', 'delivery and invoice', 'invoice annexure', 'payments balance and reminders', 'principal calculation', 'defence and procedure statement', 'jurisdiction', 'notice and response', 'notice annexure', 'principal', 'interest', 'costs', 'other relief', 'place and date', 'filing details']}

TEMPLATES['execution-service-refund-plaint'] = {
    'title': 'Plaint: refund of execution service payment',
    'description': 'A claim for repayment and damages arising from disputed execution services.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'plaintiff details', 'service address', 'defendant details', 'defendant service', 'claim', 'instructions and existing judgment', 'payment and receipt', 'agreement and refund terms', 'warrant and initial steps', 'renewal and subsequent steps', 'demands and response', 'loss and breach', 'notice and jurisdiction', 'principal relief', 'damages', 'interest and costs', 'other relief', 'place and date', 'filing details']}

# Paired application and affidavit field lists follow their document sections.
from .motions import DOCUMENTS as PAIRED_APPLICATION_DOCUMENTS, fields as application_fields
for _application_slug in PAIRED_APPLICATION_DOCUMENTS:
    TEMPLATES[_application_slug]['fields'] = application_fields(_application_slug)

TEMPLATES['leave-defend-motion']['title'] = 'Notice of motion: leave to appear and defend'
TEMPLATES['set-aside-motion']['title'] = 'Notice of motion: set aside default judgment'
TEMPLATES['reinstatement-motion']['title'] = 'Notice of motion: reinstatement of a suit'

TEMPLATES['property-rates-evidence'] = {
    'title': 'Summary of evidence: property rates recovery',
    'description': 'The evidence summary and lists accompanying a property rates recovery plaint.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'evidence summary', 'documents', 'witnesses', 'authorities', 'place and date', 'filing details']}

TEMPLATES['vehicle-sale-fraud-evidence'] = {
    'title': 'Summary of evidence: vehicle sale and disputed logbooks',
    'description': 'The evidence summary and lists accompanying a vehicle sale fraud plaint.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'evidence summary', 'documents', 'witnesses', 'authorities', 'place and date', 'filing details']}

# Salary loan summary suit documents use independent captions and field lists.
from .salary_loan import PLAINT as SALARY_PLAINT, AFFIDAVIT as SALARY_AFFIDAVIT
import re as _re
for _slug, _title, _description, _sections in (
    ('salary-loan-summary-plaint', 'Summary plaint: salary loan arrears', 'A lender claims a liquidated balance under a salary loan facility.', SALARY_PLAINT),
    ('salary-loan-verifying-affidavit', 'Affidavit: salary loan summary suit', 'A lender’s officer verifies the claim in the accompanying summary suit.', SALARY_AFFIDAVIT)):
    TEMPLATES[_slug] = {'title': _title, 'description': _description, 'fields': list(dict.fromkeys(f for _, text, _ in _sections for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .two_loan_claim import PLAINT as TWO_LOAN_PLAINT, AFFIDAVIT as TWO_LOAN_AFFIDAVIT
for _slug, _title, _description, _sections in (
    ('two-loan-summary-plaint', 'Summary plaint: two short-term loans', 'A lender claims two short-term loans from a company and its director.', TWO_LOAN_PLAINT),
    ('two-loan-verifying-affidavit', 'Affidavit verifying two-loan summary plaint', 'The lender verifies the facts of the accompanying summary plaint.', TWO_LOAN_AFFIDAVIT)):
    TEMPLATES[_slug] = {'title': _title, 'description': _description, 'fields': list(dict.fromkeys(f for _, text, _ in _sections for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

TEMPLATES['wrongful-arrest-evidence'] = {
    'title': 'Summary of evidence: wrongful arrest and detention',
    'description': 'The evidence summary and lists accompanying a wrongful arrest plaint.',
    'fields': ['court', 'case number', 'plaintiff', 'defendant', 'employment and arrest evidence', 'payment and injury evidence', 'witnesses', 'documents', 'authorities', 'place and date', 'filing details']}

from .two_loan_claim import EVIDENCE as TWO_LOAN_EVIDENCE
TEMPLATES['two-loan-evidence'] = {
    'title': 'Summary of evidence: two short-term loans',
    'description': 'The evidence summary and lists accompanying a two-loan summary plaint.',
    'fields': list(dict.fromkeys(f for _, text, _ in TWO_LOAN_EVIDENCE for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .electronic_service_affidavit import SECTIONS as ELECTRONIC_SERVICE_SECTIONS
TEMPLATES['electronic-service-affidavit'] = {
    'title': 'Affidavit of service: electronic delivery of suit papers',
    'description': 'A process server describes identification and delivery of suit papers by electronic message.',
    'fields': list(dict.fromkeys(f for _, text, _ in ELECTRONIC_SERVICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .undelivered_vehicle import SECTIONS as UNDELIVERED_VEHICLE_SECTIONS
TEMPLATES['undelivered-vehicle-plaint'] = {
    'title': 'Plaint: undelivered motor vehicle',
    'description': 'A purchaser seeks delivery or alternative relief after a vehicle sale.',
    'fields': list(dict.fromkeys(f for _, text, _ in UNDELIVERED_VEHICLE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .pledged_vehicle_loan import SECTIONS as PLEDGED_LOAN_SECTIONS
TEMPLATES['pledged-vehicle-loan-plaint'] = {
    'title': 'Plaint: friendly loan secured by a vehicle',
    'description': 'A lender seeks repayment of a friendly loan and pleads disposal of pledged vehicle security.',
    'fields': list(dict.fromkeys(f for _, text, _ in PLEDGED_LOAN_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .performance_contract import SECTIONS as PERFORMANCE_SECTIONS
TEMPLATES['performance-contract-plaint'] = {
    'title': 'Plaint: missed music performance',
    'description': 'A club claims damages for an alleged breach of a performance agreement.',
    'fields': list(dict.fromkeys(f for _, text, _ in PERFORMANCE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .series_loan import SECTIONS as SERIES_LOAN_SECTIONS
TEMPLATES['series-loan-summary-plaint'] = {
    'title': 'Plaint: loans in a series',
    'description': 'Summary endorsed plaint, supporting affidavit and evidence for a series of loans.',
    'fields': list(dict.fromkeys(f for _, text, _ in SERIES_LOAN_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .garnishee_application import SECTIONS as GARNISHEE_SECTIONS
TEMPLATES['garnishee-chamber-summons'] = {
    'title': 'Chamber summons: garnishee order nisi',
    'description': 'Ex parte chamber summons and supporting affidavit for garnishee proceedings.',
    'fields': list(dict.fromkeys(f for _, text, _ in GARNISHEE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .interdiction_injunction import SECTIONS as INTERDICTION_SECTIONS
TEMPLATES['interdiction-injunction-summons'] = {
    'title': 'Chamber summons: temporary injunction against interdiction',
    'description': 'Chamber summons and supporting affidavit concerning threatened public-service interdiction.',
    'fields': list(dict.fromkeys(f for _, text, _ in INTERDICTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .import_clearance_injunction import SECTIONS as IMPORT_CLEARANCE_SECTIONS
TEMPLATES['import-clearance-injunction'] = {
    'title': 'Chamber summons: import clearance injunction',
    'description': 'Chamber summons, affidavit and evidence summary concerning import clearance in judicial review.',
    'fields': list(dict.fromkeys(f for _, text, _ in IMPORT_CLEARANCE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .amend_plaint_application import SECTIONS as AMEND_PLAINT_SECTIONS
TEMPLATES['amend-plaint-chamber-summons'] = {
    'title': 'Chamber summons: leave to amend a plaint',
    'description': 'Chamber summons, affidavit and evidence summary seeking leave to amend an academic dispute plaint.',
    'fields': list(dict.fromkeys(f for _, text, _ in AMEND_PLAINT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .import_interim_motion import SECTIONS as IMPORT_INTERIM_SECTIONS
TEMPLATES['import-clearance-interim-motion'] = {
    'title': 'Notice of motion: interim import clearance order',
    'description': 'Ex parte interim motion, supporting affidavit and evidence summary in a judicial review import dispute.',
    'fields': list(dict.fromkeys(f for _, text, _ in IMPORT_INTERIM_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .small_claim_stay import SECTIONS as SMALL_CLAIM_STAY_SECTIONS
TEMPLATES['small-claim-stay-motion'] = {
    'title': 'Notice of motion: stay of small claim execution pending revision',
    'description': 'Notice of motion, affidavit and evidence summary seeking stay pending revision of a small claim.',
    'fields': list(dict.fromkeys(f for _, text, _ in SMALL_CLAIM_STAY_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .consent_execution_interim import SECTIONS as CONSENT_INTERIM_SECTIONS
TEMPLATES['consent-execution-interim-motion'] = {
    'title': 'Notice of motion: interim stay of consent judgment execution',
    'description': 'Interim stay notice of motion and supporting affidavit concerning execution of a consent judgment.',
    'fields': list(dict.fromkeys(f for _, text, _ in CONSENT_INTERIM_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .appeal_interim_summons import SECTIONS as APPEAL_INTERIM_SECTIONS
TEMPLATES['appeal-interim-stay-summons'] = {
    'title': 'Chamber summons: interim stay pending appeal',
    'description': 'Ex parte chamber summons, evidence summary and supporting affidavit seeking interim stay pending a substantive application for stay pending appeal.',
    'fields': list(dict.fromkeys(f for _, text, _ in APPEAL_INTERIM_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .amend_motion_application import SECTIONS as AMEND_MOTION_SECTIONS
TEMPLATES['amend-motion-chamber-summons'] = {
    'title': 'Chamber summons: amendment of motion and supporting affidavit',
    'description': 'Chamber summons, supporting affidavit and evidence summary concerning proposed changes to an application.',
    'fields': list(dict.fromkeys(f for _, text, _ in AMEND_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .execution_service_summons import SECTIONS as EXECUTION_SERVICE_SECTIONS
TEMPLATES['execution-substituted-service-summons'] = {
    'title': 'Chamber summons: substituted service of execution notices',
    'description': 'Ex parte chamber summons, process server affidavit and evidence summary concerning service of notices to show cause in execution.',
    'fields': list(dict.fromkeys(f for _, text, _ in EXECUTION_SERVICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .default_execution_stay import SECTIONS as DEFAULT_EXECUTION_STAY_SECTIONS
TEMPLATES['default-judgment-execution-stay'] = {
    'title': 'Notice of motion: stay pending application to set aside judgment',
    'description': 'Notice of motion and affirmation seeking a stay of execution pending an application to set aside an ex parte judgment.',
    'fields': list(dict.fromkeys(f for _, text, _ in DEFAULT_EXECUTION_STAY_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .security_guard_injury import SECTIONS as SECURITY_INJURY_SECTIONS
TEMPLATES['security-guard-injury-plaint'] = {
    'title': 'Plaint: injury caused by security guard',
    'description': 'Plaint for bodily injury and loss arising from an allegedly negligent shooting by a security guard.',
    'fields': list(dict.fromkeys(f for _, text, _ in SECURITY_INJURY_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .hospital_treatment_debt import SECTIONS as HOSPITAL_DEBT_SECTIONS
TEMPLATES['hospital-treatment-debt-plaint'] = {
    'title': 'Plaint: recovery of hospital treatment charges',
    'description': 'Plaint for recovery of medical treatment charges claimed from an employer.',
    'fields': list(dict.fromkeys(f for _, text, _ in HOSPITAL_DEBT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .registrar_appointment import SECTIONS as REGISTRAR_SECTIONS
TEMPLATES['registrar-appointment-plaint'] = {
    'title': 'Plaint: staff tribunal appointment and salary arrears',
    'description': 'Plaint and evidence summary concerning an unimplemented staff tribunal appointment ruling.',
    'fields': list(dict.fromkeys(f for _, text, _ in REGISTRAR_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .outdoor_advertising_refund import SECTIONS as OUTDOOR_REFUND_SECTIONS
TEMPLATES['outdoor-advertising-refund-plaint'] = {
    'title': 'Plaint: outdoor advertising fee refund',
    'description': 'Plaint and evidence summary seeking repayment of challenged outdoor advertising fees.',
    'fields': list(dict.fromkeys(f for _, text, _ in OUTDOOR_REFUND_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .gps_subscription_plaint import SECTIONS as GPS_SUBSCRIPTION_SECTIONS
TEMPLATES['gps-subscription-summary-plaint'] = {
    'title': 'Plaint: unpaid GPS tracking subscriptions',
    'description': 'Summary plaint and evidence summary for unpaid vehicle tracking subscriptions.',
    'fields': list(dict.fromkeys(f for _, text, _ in GPS_SUBSCRIPTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .perimeter_wall_contract import SECTIONS as PERIMETER_WALL_SECTIONS
TEMPLATES['perimeter-wall-contract-plaint'] = {
    'title': 'Plaint: perimeter wall construction contract',
    'description': 'Construction debt plaint and evidence summary concerning a changed perimeter wall design.',
    'fields': list(dict.fromkeys(f for _, text, _ in PERIMETER_WALL_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .attorney_loan_plaint import SECTIONS as ATTORNEY_LOAN_SECTIONS
TEMPLATES['attorney-loan-recovery-plaint'] = {
    'title': 'Plaint: loan recovery through an attorney',
    'description': 'Loan recovery plaint brought through an appointed attorney.',
    'fields': list(dict.fromkeys(f for _, text, _ in ATTORNEY_LOAN_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .land_sale_balance import SECTIONS as LAND_SALE_BALANCE_SECTIONS
TEMPLATES['land-sale-balance-summary-plaint'] = {
    'title': 'Plaint: outstanding land-sale balance',
    'description': 'Summary plaint, evidence summary and verifying affidavit for a land-sale balance.',
    'fields': list(dict.fromkeys(f for _, text, _ in LAND_SALE_BALANCE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .shop_goods_trespass import SECTIONS as SHOP_GOODS_SECTIONS
TEMPLATES['shop-goods-trespass-plaint'] = {
    'title': 'Plaint: trespass to shop goods',
    'description': 'Plaint for trespass, conversion and detention of a tenant’s stock and goods.',
    'fields': list(dict.fromkeys(f for _, text, _ in SHOP_GOODS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .agency_marketing_refund import SECTIONS as AGENCY_MARKETING_SECTIONS
TEMPLATES['agency-marketing-refund-plaint'] = {
    'title': 'Plaint: refund of agency marketing funds',
    'description': 'Plaint seeking recovery of funds advanced for real-estate marketing.',
    'fields': list(dict.fromkeys(f for _, text, _ in AGENCY_MARKETING_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .fatal_security_shooting import SECTIONS as FATAL_SECURITY_SECTIONS
TEMPLATES['fatal-security-shooting-plaint'] = {
    'title': 'Plaint: dependency following a security shooting',
    'description': 'Dependency plaint and summons arising from an alleged security officer shooting.',
    'fields': list(dict.fromkeys(f for _, text, _ in FATAL_SECURITY_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .treatment_misrepresentation import SECTIONS as TREATMENT_MISREPRESENTATION_SECTIONS
TEMPLATES['treatment-misrepresentation-plaint'] = {
    'title': 'Plaint: treatment misrepresentation',
    'description': 'Plaint and evidence summary concerning alleged misrepresentations about a medical treatment.',
    'fields': list(dict.fromkeys(f for _, text, _ in TREATMENT_MISREPRESENTATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .show_cause_substituted_service import SECTIONS as SHOW_CAUSE_SUBSTITUTED_SERVICE_SECTIONS
TEMPLATES['show-cause-substituted-service-motion'] = {
    'title': 'Notice of motion: substituted service of notice to show cause',
    'description': 'Notice of motion and supporting affidavit for substituted service of a notice to show cause.',
    'fields': list(dict.fromkeys(f for _, text, _ in SHOW_CAUSE_SUBSTITUTED_SERVICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .security_costs_chamber_summons import SECTIONS as SECURITY_COSTS_CHAMBER_SUMMONS_SECTIONS
TEMPLATES['security-costs-chamber-summons'] = {
    'title': 'Chamber summons: security for costs against a foreign party',
    'description': 'Chamber summons, supporting affidavit and summary of evidence seeking security for costs.',
    'fields': list(dict.fromkeys(f for _, text, _ in SECURITY_COSTS_CHAMBER_SUMMONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .leave_to_appeal_motion import SECTIONS as LEAVE_TO_APPEAL_MOTION_SECTIONS
TEMPLATES['leave-to-appeal-ruling-motion'] = {
    'title': 'Notice of motion: leave to appeal against a ruling',
    'description': 'Notice of motion and supporting affidavit for leave to appeal against a ruling.',
    'fields': list(dict.fromkeys(f for _, text, _ in LEAVE_TO_APPEAL_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .reinstatement_motion import SECTIONS as REINSTATEMENT_MOTION_SECTIONS
TEMPLATES['reinstatement-dismissed-suit-motion'] = {
    'title': 'Notice of motion: reinstatement of a dismissed suit',
    'description': 'Notice of motion, supporting affidavit and summary of evidence for reinstatement of a dismissed suit.',
    'fields': list(dict.fromkeys(f for _, text, _ in REINSTATEMENT_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .social_media_injunction import SECTIONS as SOCIAL_MEDIA_INJUNCTION_SECTIONS
TEMPLATES['social-media-interim-injunction-motion'] = {
    'title': 'Notice of motion: interim injunction restraining social-media publications',
    'description': 'Notice of motion and supporting affidavit for an interim injunction restraining social-media publications.',
    'fields': list(dict.fromkeys(f for _, text, _ in SOCIAL_MEDIA_INJUNCTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .shareholder_derivative_injunction import SECTIONS as SHAREHOLDER_DERIVATIVE_INJUNCTION_SECTIONS
TEMPLATES['shareholder-derivative-injunction-summons'] = {
    'title': 'Chamber summons: temporary injunction in shareholder derivative proceedings',
    'description': 'Chamber summons and supporting affidavit for a temporary injunction restraining a majority shareholder from dealing with company funds pending a derivative suit.',
    'fields': list(dict.fromkeys(f for _, text, _ in SHAREHOLDER_DERIVATIVE_INJUNCTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .set_aside_taxation_motion import SECTIONS as SET_ASIDE_TAXATION_SECTIONS
TEMPLATES['set-aside-taxation-dismissal-motion'] = {
    'title': 'Notice of motion: set aside dismissal of taxation application for non-attendance',
    'description': 'Application to set aside the taxing officer’s dismissal of a taxation application for non-attendance on sufficient cause (illness), with affidavit.',
    'fields': list(dict.fromkeys(f for _, text, _ in SET_ASIDE_TAXATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .set_aside_ex_parte_motion import SECTIONS as SET_ASIDE_EX_PARTE_SECTIONS
TEMPLATES['set-aside-ex-parte-motion'] = {
    'title': 'Notice of motion: set aside an ex parte order for non-service of hearing notice',
    'description': 'Application to set aside an ex parte order and proceedings for failure to serve the hearing notice, with affidavit setting out the cause-list and ECCMIS record.',
    'fields': list(dict.fromkeys(f for _, text, _ in SET_ASIDE_EX_PARTE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .enlarge_time_defence_motion import SECTIONS as ENLARGE_TIME_DEFENCE_SECTIONS
TEMPLATES['enlarge-time-defence-motion'] = {
    'title': 'Notice of motion: extension of time to file a written statement of defence',
    'description': 'Application to enlarge time to file a written statement of defence and to adopt a statement already on the record, with affidavit and summary of evidence.',
    'fields': list(dict.fromkeys(f for _, text, _ in ENLARGE_TIME_DEFENCE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .security_costs_appeal_motion import SECTIONS as SECURITY_COSTS_APPEAL_SECTIONS
TEMPLATES['security-costs-appeal-motion'] = {
    'title': 'Notice of motion: security for costs in the Court of Appeal',
    'description': 'Application to the Court of Appeal for an order that the appellant furnish security for the decreed sums, the costs of the suit and further security for the costs of opposing the appeal, with affidavit and summary of evidence.',
    'fields': list(dict.fromkeys(f for _, text, _ in SECURITY_COSTS_APPEAL_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .stay_execution_appeal_motion import SECTIONS as STAY_EXECUTION_APPEAL_SECTIONS
TEMPLATES['stay-execution-appeal-motion'] = {
    'title': 'Notice of motion: stay of execution pending appeal in the Court of Appeal',
    'description': 'Application to the Court of Appeal to stay execution of a High Court judgment and decree pending determination of a pending appeal, with affidavit and summary of evidence.',
    'fields': list(dict.fromkeys(f for _, text, _ in STAY_EXECUTION_APPEAL_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .stay_execution_submissions import SECTIONS as STAY_EXECUTION_SUBMISSIONS_SECTIONS
TEMPLATES['stay-execution-submissions'] = {
    'title': 'Written submissions: stay of execution pending appeal in the Court of Appeal',
    'description': 'Written submissions in support of an application to the Court of Appeal to stay execution of a High Court judgment and decree pending determination of a pending appeal.',
    'fields': list(dict.fromkeys(f for _, text, _ in STAY_EXECUTION_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .substituted_service_submissions import SECTIONS as SUBSTITUTED_SERVICE_SUBMISSIONS_SECTIONS
TEMPLATES['substituted-service-submissions'] = {
    'title': 'Written submissions: substituted service and extension of time',
    'description': 'Written submissions in support of a chamber summons under Order 5 rules 1(2), 18 and 32 of the Civil Procedure Rules seeking extension of time and substituted service of summons to file a defence.',
    'fields': list(dict.fromkeys(f for _, text, _ in SUBSTITUTED_SERVICE_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .appeal_strike_out_motion import SECTIONS as APPEAL_STRIKE_OUT_SECTIONS
from .election_petition_appeal_strike_out_motion import SECTIONS as ELECTION_PETITION_APPEAL_STRIKE_OUT_SECTIONS
from .attachment_before_judgment_summons import SECTIONS as ATTACHMENT_BEFORE_JUDGMENT_SUMMONS_SECTIONS
from .administrator_ad_litem_execution_motion import SECTIONS as ADMINISTRATOR_AD_LITEM_EXECUTION_SECTIONS
from .execution_stay_reply_affidavit import SECTIONS as EXECUTION_STAY_REPLY_AFFIDAVIT_SECTIONS
TEMPLATES['appeal-strike-out-motion'] = {
    'title': 'Notice of motion: strike out notice of appeal for failure to institute the appeal',
    'description': 'Application to the Court of Appeal to strike out a notice of appeal (treated as withdrawn) where the intended appellant has failed to take the essential steps to institute the appeal within the prescribed time, with affidavit and summary of evidence.',
    'fields': list(dict.fromkeys(f for _, text, _ in APPEAL_STRIKE_OUT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['election-petition-appeal-strike-out-motion'] = {
    'title': 'Notice of motion: strike out an election petition appeal for failure to take essential steps',
    'description': 'Application to the Court of Appeal to strike out an election petition appeal for want of a valid oral notice of appeal, non-service of the notice of appeal and a record of appeal filed out of time, with supporting affidavit and summary of evidence.',
    'fields': list(dict.fromkeys(f for _, text, _ in ELECTION_PETITION_APPEAL_STRIKE_OUT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['attachment-before-judgment-summons'] = {
    'title': 'Chamber summons (ex parte): attachment of movable property before judgment',
    'description': "Ex parte chamber summons for a warrant of attachment of a respondent's movable property before judgment where the claimant shows a recoverable debt and a risk of dissipation, with supporting affidavit and summary of evidence.",
    'fields': list(dict.fromkeys(f for _, text, _ in ATTACHMENT_BEFORE_JUDGMENT_SUMMONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['administrator-ad-litem-execution-motion'] = {
    'title': 'Notice of motion: appointment of an administrator ad litem for execution of an outstanding judgment',
    'description': "Notice of motion and supporting affidavit seeking limited letters of administration ad litem in favour of a deceased judgment debtor's survivors so that an outstanding judgment can be executed, with substitution of the administrators for the deceased and amendment of the pleadings in the head suit.",
    'fields': list(dict.fromkeys(f for _, text, _ in ADMINISTRATOR_AD_LITEM_EXECUTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['execution-stay-reply-affidavit'] = {
    'title': 'Affidavit in reply: judgment creditor opposing an application to stay execution',
    'description': 'Judgment creditor affidavit in reply in an execution-stage application to stay execution, opposing paragraph by paragraph, raising a preliminary objection, relying on effective service as the basis of the decree and on the applicant guarantor position, and exhibiting the facility and guarantee documents.',
    'fields': list(dict.fromkeys(f for _, text, _ in EXECUTION_STAY_REPLY_AFFIDAVIT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .substituted_party_submissions import SECTIONS as SUBSTITUTED_PARTY_SUBMISSIONS_SECTIONS
TEMPLATES['substituted-party-submissions'] = {
    'title': 'Written submissions: substitution of a deceased party in a pending appeal',
    'description': 'Written submissions in support of an application to substitute a deceased party in a pending appeal or application in the Court of Appeal, including appointment as legal representative and a limited grant to a nominee.',
    'fields': list(dict.fromkeys(f for _, text, _ in SUBSTITUTED_PARTY_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .interim_administrators_opposition import SECTIONS as INTERIM_ADMINISTRATORS_OPPOSITION_SECTIONS
TEMPLATES['interim-administrators-opposition'] = {
    'title': 'Affidavit in reply: opposition to appointment of interim administrators pending appeal',
    'description': 'Affidavit in reply opposing an application to appoint interim administrators of a deceased person\'s estate pending appeal, on the footing of a subsisting judgment, a non-appointed stay of execution, and a proposed restricted, court-supervised variation of the stay with escrow accounting.',
    'fields': list(dict.fromkeys(f for _, text, _ in INTERIM_ADMINISTRATORS_OPPOSITION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .respondent_reply_affidavit import SECTIONS as RESPONDENT_REPLY_AFFIDAVIT_SECTIONS
TEMPLATES['respondent-reply-affidavit'] = {
    'title': 'Respondent\'s affidavit in reply: opposition to an application',
    'description': 'General template for a respondent\'s affidavit in reply opposing an application, with preliminary points of law, calibre of paragraph-by-paragraph responses, a defence of the prior decision, an assertion of the deponent\'s acquired interest and an opposition and truth clause.',
    'fields': list(dict.fromkeys(f for _, text, _ in RESPONDENT_REPLY_AFFIDAVIT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .reinstate_appeal_submissions import SECTIONS as REINSTATE_APPEAL_SUBMISSIONS_SECTIONS
TEMPLATES['reinstate-appeal-submissions'] = {
    'title': 'Written submissions: opposition to reinstatement of an appeal dismissed for non-appearance',
    'description': 'Respondent\'s written submissions opposing an application to set aside the dismissal of an appeal for non-attendance and reinstate the appeal, applying the sufficient-cause test, the presumption of service on the advocate on record and the notice-to-registrar requirement on change of advocates.',
    'fields': list(dict.fromkeys(f for _, text, _ in REINSTATE_APPEAL_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .stay_execution_opposition import SECTIONS as STAY_EXECUTION_OPPOSITION_SECTIONS
TEMPLATES['stay-execution-opposition'] = {
    'title': 'Affidavit in opposition to stay of execution pending appeal',
    'description': 'Respondent\'s affidavit in opposition to an application for stay of execution pending appeal, with analysis of the decree under execution, computation of sums due, successive litigation history, no security offered and a counter-proposal to deposit the decretal sum or an unconditional bank guarantee failing which the stay lapses.',
    'fields': list(dict.fromkeys(f for _, text, _ in STAY_EXECUTION_OPPOSITION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .interim_escrow_submissions import SECTIONS as INTERIM_ESCROW_SUBMISSIONS_SECTIONS
TEMPLATES['interim-escrow-submissions'] = {
    'title': 'Written submissions: interim protection of estate rental proceeds pending appeal',
    'description': 'Applicants\' written submissions in an application for an order halting collection of rent from deceased\'s estate properties and for a court-managed escrow account where proceeds must be deposited pending determination of an appeal.',
    'fields': list(dict.fromkeys(f for _, text, _ in INTERIM_ESCROW_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .reopening_opposition_affidavit import SECTIONS as REOPENING_OPPOSITION_AFFIDAVIT_SECTIONS
TEMPLATES['reopening-opposition-affidavit'] = {
    'title': 'Affidavit in opposition to re-opening or reviewing an appellate judgment',
    'description': 'Affidavit in opposition to an application to recall or review a concluded appellate judgment and admit allegedly newly discovered evidence, applying finality, chain-of-discovery, laches and inherent-jurisdiction limits.',
    'fields': list(dict.fromkeys(f for _, text, _ in REOPENING_OPPOSITION_AFFIDAVIT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .administrator_pendente_lite_opposition import SECTIONS as ADMINISTRATOR_PENDENTE_LITE_OPPOSITION_SECTIONS
TEMPLATES['administrator-pendente-lite-opposition'] = {
    'title': 'Affidavit in opposition to the appointment of an administrator pendente lite',
    'description': 'Affidavit in opposition to appointment of an administrator pendente lite, applying the no-competent-appeal ground, the limited scope and strict-neutrality requirements of the succession provision, the estate-stability rebuttal and the pre-emption-of-appeal/abuse-of-process analysis.',
    'fields': list(dict.fromkeys(f for _, text, _ in ADMINISTRATOR_PENDENTE_LITE_OPPOSITION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .stay_proceedings_motion import SECTIONS as STAY_PROCEEDINGS_MOTION_SECTIONS
TEMPLATES['stay-proceedings-motion'] = {
    'title': 'Notice of motion: stay of proceedings pending appeal',
    'description': 'Notice of motion and supporting affidavit (with schematic written submissions) seeking a stay of lower-court or interlocutory proceedings pending appeal, applying the direct-filing, exceptional circumstances, undue prejudice, abuse-of-process and appeal-rendered-nugatory tests.',
    'fields': list(dict.fromkeys(f for _, text, _ in STAY_PROCEEDINGS_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .stay_leave_appeal_motion import SECTIONS as STAY_LEAVE_APPEAL_MOTION_SECTIONS
TEMPLATES['stay-leave-appeal-motion'] = {
    'title': 'Notice of motion: stay of execution pending leave to appeal',
    'description': 'Notice of motion and supporting affidavit (with schematic written submissions) seeking a stay of execution pending a leave-to-appeal application, with a mandatory injunction preserving the status quo over land undergoing subdivision and alienation, and readiness to provide security.',
    'fields': list(dict.fromkeys(f for _, text, _ in STAY_LEAVE_APPEAL_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .administrator_ad_litem_motion import SECTIONS as ADMINISTRATOR_AD_LITEM_MOTION_SECTIONS
TEMPLATES['administrator-ad-litem-motion'] = {
    'title': 'Notice of motion: appointment of an administrator ad litem (pending appeal / mediation settlement)',
    'description': 'Notice of motion and supporting affidavit (with schematic written submissions and summary of evidence) seeking appointment of an administrator ad litem for the limited purpose of representing the estate of a deceased appellant in a pending appeal and giving effect to a mediated settlement, with substitution of the deceased party and adoption of the settlement.',
    'fields': list(dict.fromkeys(f for _, text, _ in ADMINISTRATOR_AD_LITEM_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .set_aside_non_service_submissions import SECTIONS as SET_ASIDE_NON_SERVICE_SECTIONS
TEMPLATES['set-aside-non-service-submissions'] = {
    'title': 'Written submissions: setting aside an ex parte judgment for non-service (sufficient cause and fraud)',
    'description': 'Applicant written submissions in support of an application to set aside an ex parte judgment and decree for failure to serve the defendant with summons, applying the sufficient-cause test, the invalidity of substituted service without court order, instructions-less representation by purported advocates and the fraud-and-forgery investigation on a sufficiency-of-particulars basis.',
    'fields': list(dict.fromkeys(f for _, text, _ in SET_ASIDE_NON_SERVICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .bill_of_costs_taxation import SECTIONS as BILL_OF_COSTS_TAXATION_SECTIONS
TEMPLATES['bill-of-costs-taxation'] = {
    'title': 'Bill of costs for taxation in a civil appeal',
    'description': 'Bill of costs for taxation in a Court of Appeal civil matter, drawn in item/folio/scale format with instructions fees keyed to the subject-matter value and each opposed interlocutory application, disbursements, certification of folios and the taxation certificate block.',
    'fields': list(dict.fromkeys(f for _, text, _ in BILL_OF_COSTS_TAXATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .counterclaim_strike_out_opposition import SECTIONS as COUNTERCLAIM_STRIKE_OUT_OPPOSITION_SECTIONS
TEMPLATES['counterclaim-strike-out-opposition'] = {
    'title': 'Respondent written submissions in opposition to striking out a counterclaim',
    'description': 'Respondent written submissions in opposition to a motion to strike out a counterclaim as barred, frivolous, vexatious or misconceived, applying Order 8 rules 2, 7, 8, 9 and 10 CPR (identification, title, service and appearance of added parties), the Nampera Trading v Ssemwanje distinction on non-served added parties, costs under s. 27(2) CPA and the Article 126(2)(e) Constitution substantial-justice plea.',
    'fields': list(dict.fromkeys(f for _, text, _ in COUNTERCLAIM_STRIKE_OUT_OPPOSITION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .taxation_bill_of_costs_submissions import SECTIONS as TAXATION_BILL_OF_COSTS_SUBMISSIONS_SECTIONS
from .small_claims_demand_notice import SECTIONS as SMALL_CLAIMS_DEMAND_NOTICE_SECTIONS
from .change_of_advocates_notice import SECTIONS as CHANGE_OF_ADVOCATES_NOTICE_SECTIONS
from .summary_suit_set_aside_summons import SECTIONS as SUMMARY_SUIT_SET_ASIDE_SUMMONS_SECTIONS
from .contempt_court_motion import SECTIONS as CONTEMPT_COURT_MOTION_SECTIONS
from .election_petition_po_submissions_respondent import SECTIONS as ELECTION_PETITION_PO_SUBMISSIONS_RESPONDENT_SECTIONS
from .election_petition_po_submissions_petitioner import SECTIONS as ELECTION_PETITION_PO_SUBMISSIONS_PETITIONER_SECTIONS
from .execution_application_decree import SECTIONS as EXECUTION_APPLICATION_DECREE_SECTIONS
from .execution_show_cause_notice import SECTIONS as EXECUTION_SHOW_CAUSE_NOTICE_SECTIONS
from .taxation_hearing_notice import SECTIONS as TAXATION_HEARING_NOTICE_SECTIONS
TEMPLATES['taxation-bill-of-costs-submissions'] = {
    'title': 'Written submissions: in support of a bill of costs at taxation',
    'description': 'Written submissions in support of a bill of costs on taxation in the Court of Appeal civil jurisdiction, anchored in Rule 9 of the Third Schedule to the Judicature (Court of Appeal Rules) Directions, covering the value of the subject matter and the ten per cent instruction-fee band, the authorities on quantum and consistency, perusal and attendance items, VAT with certificate, disbursements and the prayer.',
    'fields': list(dict.fromkeys(f for _, text, _ in TAXATION_BILL_OF_COSTS_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['small-claims-demand-notice'] = {
    'title': 'Notice of demand (Small Claims Procedure)',
    'description': 'Pre-claim notice of demand under the Small Claims Procedure demanding payment or settlement within fourteen (14) days, identifying the claimant, the sum claimed in words and figures, the nature of the debt and the consequence of failure (a claim for a decree and permitted expenses).',
    'fields': list(dict.fromkeys(f for _, text, _ in SMALL_CLAIMS_DEMAND_NOTICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['change-of-advocates-notice'] = {
    'title': 'Notice of change of advocates',
    'description': 'Notice by incoming advocates that they have been instructed to take over conduct of the suit and all related matters from former advocates, fixing the service address for notices, correspondence and court process, and to be served on the other side with a copy to the former firm.',
    'fields': list(dict.fromkeys(f for _, text, _ in CHANGE_OF_ADVOCATES_NOTICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['summary-suit-set-aside-summons'] = {
    'title': 'Amended chamber summons: set aside ex parte judgment in a summary suit',
    'description': 'Amended chamber summons under Article 28 and 126(2)(e) of the Constitution, s.98 CPA, s.37 Judicature Act and Orders 9, 36 and 52 CPR seeking to set aside the ex parte judgment and decree in a summary suit, grant unconditional leave to appear and defend, stay pending execution or taxation proceedings and declare service improper and ineffective.',
    'fields': list(dict.fromkeys(f for _, text, _ in SUMMARY_SUIT_SET_ASIDE_SUMMONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['contempt-court-motion'] = {
    'title': 'Notice of motion: contempt of court for disobedience of a court order',
    'description': 'Notice of motion and supporting affidavit citing a respondent for contempt for disobedience of an interim injunction or other subsisting order (s.33 Judicature Act, s.98 CPA, Order 52 CPR), seeking a declaration of contempt, an order for strict compliance, personal appearance to show cause, committal and/or a fine, restoration of compliance and costs.',
    'fields': list(dict.fromkeys(f for _, text, _ in CONTEMPT_COURT_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['election-petition-po-submissions-respondent'] = {
    'title': 'Written submissions for the respondent: preliminary point of law (premature petition)',
    "description": "Respondent's written submissions that the election petition is premature and must be struck out with costs: the fourteen-day window under the Local Governments Act runs from notification of results in the Gazette, the gazetting requirement is mandatory, and a premature petition is a nullity (Byakatonda v Kamahingo; Makula International v Cardinal Nsubuga; Kijjambu Sowedi v Ssebidde; Zawedde Aidah; Byarugaba Mustafa v Ampaire).",
    'fields': list(dict.fromkeys(f for _, text, _ in ELECTION_PETITION_PO_SUBMISSIONS_RESPONDENT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['election-petition-po-submissions-petitioner'] = {
    'title': 'Written submissions for the petitioner in reply: preliminary point of law (gazetting not required)',
    "description": "Petitioner's reply submissions that the preliminary point of law should be overruled: no gazetting is required for village/parish chairperson elections (FDC v Electoral Commission HCMC 234/238 of 2018), gazetting was overtaken by events where swearing-in already occurred (Wembabazi v NRM Elections Disputes Tribunal), and the Local Governments Act is a self-contained special statute to be read literally (expressum facit cessare tacitum).",
    'fields': list(dict.fromkeys(f for _, text, _ in ELECTION_PETITION_PO_SUBMISSIONS_PETITIONER_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['execution-application-decree'] = {
    'title': 'Application for execution of a decree (itemized form)',
    'description': 'Application for execution of a decree (Order 22) in tabular form reciting the suit number, parties, date of decree, appeal status, payment or adjustment, previous applications, the decree or relief granted with interest particulars, costs awarded, the persons against whom execution is sought and the mode in which the court assistance is required, with counsel declaration.',
    'fields': list(dict.fromkeys(f for _, text, _ in EXECUTION_APPLICATION_DECREE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['execution-show-cause-notice'] = {
    'title': 'Notice to show cause why execution should not issue (Order 22 rule 19)',
    "description": "Court-issued notice to the judgment debtor to appear on a fixed return day to show cause why execution should not be granted, where the applicant claims transfer of the decree by assignment; signed and sealed by the court; drawn and filed by the applicant's advocate.",
    'fields': list(dict.fromkeys(f for _, text, _ in EXECUTION_SHOW_CAUSE_NOTICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['taxation-hearing-notice'] = {
    'title': 'Taxation hearing notice (ECCMIS)',
    'description': 'Court-issued taxation hearing notice fixing the date, time and seat of the taxation of a bill of costs, warning that an absent party may be taxed in absence, bearing the ECCMIS security code block for first-time case access and to be served on both parties.',
    'fields': list(dict.fromkeys(f for _, text, _ in TAXATION_HEARING_NOTICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .notice_of_withdrawal import SECTIONS as NOTICE_OF_WITHDRAWAL_SECTIONS
TEMPLATES['notice-of-withdrawal'] = {
    'title': 'Notice of withdrawal of an application',
    'description': 'Notice by the applicant that a pending civil or taxation application is wholly withdrawn (for example under Rule 94 of the Court of Appeal Rules), reciting the parties and the application, the withdrawal against all or some respondents, the costs position agreed or reserved under the settlement, mediation or consent instrument, and lodgment with the registry.',
    'fields': list(dict.fromkeys(f for _, text, _ in NOTICE_OF_WITHDRAWAL_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .taxation_application import SECTIONS as TAXATION_APPLICATION_SECTIONS
TEMPLATES['taxation-application'] = {
    'title': 'Notice of motion and affidavit in support: bill of costs be taxed',
    'description': 'Notice of motion and affidavit in support (Advocates (Remuneration and Taxation of Costs) Regulations) asking the court to tax a bill of costs dated and quantified, and to issue a certificate of taxation for the amount taxed and allowed, grounded in a default judgment with costs and supported by annexed judgment and bill.',
    'fields': list(dict.fromkeys(f for _, text, _ in TAXATION_APPLICATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .taxation_opposition_submissions import SECTIONS as TAXATION_OPPOSITION_SUBMISSIONS_SECTIONS
TEMPLATES['taxation-opposition-submissions'] = {
    'title': "Respondent's arguments in opposition to a bill of costs",
    'description': 'Respondent written arguments in opposition to a bill of costs at taxation: preliminary objections on points of law (costs of a separate proceeding, manifest excess, misplaced taxation fee, duplication, mathematical inconsistency, ambiguous presentation), an item-by-item OPPOSED table with counter-figures, opposition to attendances and disbursements (ECCMIS, receipts), and the prayer in the alternative.',
    'fields': list(dict.fromkeys(f for _, text, _ in TAXATION_OPPOSITION_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .taxation_rejoinder_submissions import SECTIONS as TAXATION_REJOINDER_SUBMISSIONS_SECTIONS
TEMPLATES['taxation-rejoinder-submissions'] = {
    'title': "Applicant's rejoinder submissions at the taxation of a bill of costs",
    'description': 'Applicant short rejoinder at taxation: disbursements explained against ECCMIS verification (filing fees, clerk transport, commissioning fee), rebuttal of the novelty objection using the volume comparison, and restatement of the principal instruction-fee authority and the figure claimed.',
    'fields': list(dict.fromkeys(f for _, text, _ in TAXATION_REJOINDER_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .preliminary_points_of_law_submissions import SECTIONS as PRELIMINARY_POINTS_OF_LAW_SUBMISSIONS_SECTIONS
TEMPLATES['preliminary-points-of-law-submissions'] = {
    'title': "Respondent's submissions on preliminary points of law",
    'description': 'Respondent written submissions on preliminary points of law capable of disposing of the suit (Order 6 rule 28 CPR): jurisdiction (creature of statute), absence of a cause of action, and abuse of process through failure to exhaust mandatory statutory remedies, with an express dismissal-with-costs prayer.',
    'fields': list(dict.fromkeys(f for _, text, _ in PRELIMINARY_POINTS_OF_LAW_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .constitutional_notice_of_presentation import SECTIONS as CONSTITUTIONAL_NOTICE_OF_PRESENTATION_SECTIONS
TEMPLATES['constitutional-notice-of-presentation'] = {
    'title': 'Notice of presentation of a constitutional petition',
    'description': 'Court-issued notice to the respondent (for example the Attorney General) that a constitutional petition has been filed, requiring an answer within the period fixed by the Constitutional Petitions Rules, warning that judgment may be given in absence, signed and sealed by the Registrar.',
    'fields': list(dict.fromkeys(f for _, text, _ in CONSTITUTIONAL_NOTICE_OF_PRESENTATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .consent_judgment_execution_application import SECTIONS as CONSENT_JUDGMENT_EXECUTION_APPLICATION_SECTIONS
TEMPLATES['consent-judgment-execution-application'] = {
    'title': 'Application for execution of a consent judgment by arrest and detention',
    'description': 'Table-form execution application (Order 22, Miscellaneous Application) for a consent judgment: suit and consent dates, appeal/adjustment/previous applications rows, decretal amount and costs, total, against whom execution is sought, and execution by arrest and detention of the judgment debtor, with the consent judgment extract (by consent of both parties, court-approved, final settlement and execution-on-default clauses).',
    'fields': list(dict.fromkeys(f for _, text, _ in CONSENT_JUDGMENT_EXECUTION_APPLICATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .small_claims_execution_application import SECTIONS as SMALL_CLAIMS_EXECUTION_APPLICATION_SECTIONS
TEMPLATES['small-claims-execution-application'] = {
    'title': 'Small Claims execution application: warrant of arrest (Order 22 rule 8 CPR)',
    'description': 'Judgment creditor application to the Chief Magistrate under the Judicature (Small Claims Procedure) Rules 2011 and Order 22 rule 8 CPR for execution of a small claims decree by warrant of arrest: decretal sum, filing fees, total, against whom execution is sought, warrant of arrest with interest, and the small claims decree extract (ordered in the claimant\'s presence, absent the respondent).',
    'fields': list(dict.fromkeys(f for _, text, _ in SMALL_CLAIMS_EXECUTION_APPLICATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .arrest_warrant_execution import SECTIONS as ARREST_WARRANT_EXECUTION_SECTIONS
from .arrest_warrant_renewal_application import SECTIONS as ARREST_WARRANT_RENEWAL_SECTIONS
from .bailiff_recommendation_letter import SECTIONS as BAILIFF_RECOMMENDATION_LETTER_SECTIONS
from .garnishee_reply_affidavit_insolvency import SECTIONS as GARNISHEE_REPLY_AFFIDAVIT_INSOLVENCY_SECTIONS
from .insolvency_liquidation_petition import SECTIONS as INSOLVENCY_LIQUIDATION_PETITION_SECTIONS
from .show_cause_government_objection_submissions import SECTIONS as SHOW_CAUSE_GOVERNMENT_OBJECTION_SECTIONS
from .show_cause_reply_submissions_applicant import SECTIONS as SHOW_CAUSE_REPLY_SUBMISSIONS_APPLICANT_SECTIONS
from .representative_action_chamber_summons import SECTIONS as REPRESENTATIVE_ACTION_CHAMBER_SUMMONS_SECTIONS
from .representative_action_supporting_affidavit import SECTIONS as REPRESENTATIVE_ACTION_SUPPORTING_AFFIDAVIT_SECTIONS
from .motor_vehicle_declaration_transfer import SECTIONS as MOTOR_VEHICLE_DECLARATION_TRANSFER_SECTIONS
from .trial_bundle_document_list import SECTIONS as TRIAL_BUNDLE_DOCUMENT_LIST_SECTIONS

TEMPLATES['arrest-warrant-execution'] = {
    'title': 'Warrant of arrest in execution (Order 22 rule 35)',
    'description': 'Court-issued template for a warrant of arrest in execution: direction to a licensed bailiff, arrest command unless the decretal sum and taxed costs are paid, return endorsement by the stated date, police-assistance direction and court authentication. Template only; the court supplies signature and seal.',
    'fields': list(dict.fromkeys(f for _, text, _ in ARREST_WARRANT_EXECUTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['arrest-warrant-renewal-application'] = {
    'title': 'Application to renew an expired warrant of arrest',
    'description': 'Bailiff’s application to the Registrar or Chief Magistrate to renew an expired unexecuted warrant of arrest in execution, identifying the trace, the unpaid decretal balance, the attached expired warrants and the consent-guarantor position where applicable.',
    'fields': list(dict.fromkeys(f for _, text, _ in ARREST_WARRANT_RENEWAL_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['bailiff-recommendation-letter'] = {
    'title': 'Recommendation of court bailiff letter',
    'description': 'Advocate’s letter recommending a licensed court bailiff to receive and execute a warrant, enclosing the bailiff’s licence and requesting lawful assistance from the court and police.',
    'fields': list(dict.fromkeys(f for _, text, _ in BAILIFF_RECOMMENDATION_LETTER_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['garnishee-reply-affidavit-insolvency'] = {
    'title': 'Affidavit in reply to garnishee application; insolvency bar',
    'description': 'Judgment debtor’s affidavit in reply to an ex parte garnishee chamber summons, acknowledging the decree, disputing taxation, offering compromise and pleading pending insolvency proceedings as a bar to the execution sought, with the petition annexed.',
    'fields': list(dict.fromkeys(f for _, text, _ in GARNISHEE_REPLY_AFFIDAVIT_INSOLVENCY_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['insolvency-liquidation-petition'] = {
    'title': 'Petition for liquidation of company unable to pay debts',
    'description': 'Petition for liquidation under the Insolvency Act where the company has failed to comply with a statutory demand after judgment, with debt history, execution attempts, insolvency assertion and prayers.',
    'fields': list(dict.fromkeys(f for _, text, _ in INSOLVENCY_LIQUIDATION_PETITION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['show-cause-government-objection-submissions'] = {
    'title': 'Submissions against execution: Government entity objection',
    'description': 'Judgment debtor’s submissions on notice to show cause why execution should not issue, invoking the Government Proceedings Act, Constitution Articles 153 and 154, the Civil Procedure (Government Proceedings) Rules and Nampogo v Attorney General.',
    'fields': list(dict.fromkeys(f for _, text, _ in SHOW_CAUSE_GOVERNMENT_OBJECTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['show-cause-reply-submissions-applicant'] = {
    'title': 'Applicant’s reply submissions on notice to show cause',
    'description': 'Judgment creditor’s reply to a preliminary objection on a notice to show cause in execution: unimpeached Order 36 judgment, part-executed garnishee absolute order, circular timing, collateral-attack bar and prayers.',
    'fields': list(dict.fromkeys(f for _, text, _ in SHOW_CAUSE_REPLY_SUBMISSIONS_APPLICANT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['representative-action-chamber-summons'] = {
    'title': 'Representative action chamber summons',
    'description': 'Chamber summons under Order 1 rule 8 CPR for a representative order where many persons have the same interest and seek the same relief against the same respondents.',
    'fields': list(dict.fromkeys(f for _, text, _ in REPRESENTATIVE_ACTION_CHAMBER_SUMMONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['representative-action-supporting-affidavit'] = {
    'title': 'Representative action supporting affidavit',
    'description': 'Affidavit supporting an Order 1 rule 8 representative-action chamber summons, with authority from the class, same-interest evidence, publication or meeting proof and requested representative order.',
    'fields': list(dict.fromkeys(f for _, text, _ in REPRESENTATIVE_ACTION_SUPPORTING_AFFIDAVIT_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['motor-vehicle-declaration-transfer'] = {
    'title': 'Notice of motion: beneficial ownership of motor vehicle and transfer',
    'description': 'Notice of motion under section 98 CPA and Order 52 CPR seeking a declaration of beneficial ownership of a motor vehicle, transfer by the Motor Vehicle Registry and costs, with diligent-search and advertisement proof.',
    'fields': list(dict.fromkeys(f for _, text, _ in MOTOR_VEHICLE_DECLARATION_TRANSFER_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['trial-bundle-document-list'] = {
    'title': 'Trial bundle document list',
    'description': 'Paginated trial bundle index listing items, page ranges, descriptions and exhibit marks for the hearing, with a note that the bundle is a reference tool and not proof of admissibility.',
    'fields': list(dict.fromkeys(f for _, text, _ in TRIAL_BUNDLE_DOCUMENT_LIST_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .eviction_order_application import SECTIONS as EVICTION_ORDER_APPLICATION_SECTIONS
from .eviction_notice import SECTIONS as EVICTION_NOTICE_SECTIONS
from .bailiff_return_of_warrant_letter import SECTIONS as BAILIFF_RETURN_OF_WARRANT_LETTER_SECTIONS
from .warrant_of_attachment_sale import SECTIONS as WARRANT_OF_ATTACHMENT_SALE_SECTIONS
from .stay_execution_opposition_submissions import SECTIONS as STAY_EXECUTION_OPPOSITION_SUBMISSIONS_SECTIONS
from .judicial_review_notice_motion import SECTIONS as JUDICIAL_REVIEW_NOTICE_MOTION_SECTIONS
from .human_rights_enforcement_motion import SECTIONS as HUMAN_RIGHTS_ENFORCEMENT_MOTION_SECTIONS
from .caveat_removal_motion import SECTIONS as CAVEAT_REMOVAL_MOTION_SECTIONS
from .vehicle_seizure_release_motion import SECTIONS as VEHICLE_SEIZURE_RELEASE_MOTION_SECTIONS
from .mental_health_adjudication_motion import SECTIONS as MENTAL_HEALTH_ADJUDICATION_MOTION_SECTIONS
from .nira_disclosure_motion import SECTIONS as NIRA_DISCLOSURE_MOTION_SECTIONS
from .distress_for_rent_certificate_motion import SECTIONS as DISTRESS_FOR_RENT_CERTIFICATE_MOTION_SECTIONS
from .tenant_lockout_re_entry_motion import SECTIONS as TENANT_LOCKOUT_RE_ENTRY_MOTION_SECTIONS
from .review_of_decree_motion import SECTIONS as REVIEW_OF_DECREE_MOTION_SECTIONS
from .election_petition_expunge_affidavits_submissions import SECTIONS as ELECTION_PETITION_EXPUNGE_AFFIDAVITS_SUBMISSIONS_SECTIONS
TEMPLATES['eviction-order-application'] = {
    'title': 'Application for eviction order (Land Evictions Practice Directions, 2021)',
    'description': 'Judgment creditor’s application under the Constitution (Land Evictions) (Practice) Directions, 2021 for an eviction order against specifically identified persons occupying the land in breach of the judgment: interest by registered title, judgment relied on, 60-day voluntary vacation prayer, prescribed Form A order, prescribed notice, warrant of eviction and court-bailiff execution with return of eviction.',
    'fields': list(dict.fromkeys(f for _, text, _ in EVICTION_ORDER_APPLICATION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['eviction-notice'] = {
    'title': 'Notice of eviction (Land Evictions Practice Directions, 2021)',
    'description': 'Court-issued notice of eviction under the Constitution (Land Evictions) (Practice) Directions, 2021: persons identified in the eviction order, land description, date to vacate and remove household and movable property, consequences of non-compliance (warrant of eviction and licensed court-bailiff execution) and a note that the notice does not authorise eviction of persons outside the order. Template only; the court supplies date, hand and seal.',
    'fields': list(dict.fromkeys(f for _, text, _ in EVICTION_NOTICE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['bailiff-return-of-warrant-letter'] = {
    'title': 'Bailiff’s return of warrant of arrest letter',
    'description': 'Court bailiff’s letter returning an unexecuted warrant of arrest to the Deputy Registrar with the trace efforts and a request for renewal of a fresh warrant against all judgment debtors; encloses the returned warrant and copies counsel for the judgment creditor.',
    'fields': list(dict.fromkeys(f for _, text, _ in BAILIFF_RETURN_OF_WARRANT_LETTER_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['warrant-of-attachment-sale'] = {
    'title': 'Warrant of attachment and sale of movable property in execution (Order 22 rule 40)',
    'description': 'Court-issued warrant of attachment and sale of movable property in execution under Order 22 rule 40 CPR: direction to a licensed bailiff to attach the movable property in the attached schedule and sell by public auction unless the decretal sum and execution costs are paid, return command, police facilitation, 30-day notification-of-sale requirement and court authentication. Template only; the court supplies signature and seal.',
    'fields': list(dict.fromkeys(f for _, text, _ in WARRANT_OF_ATTACHMENT_SALE_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['stay-execution-opposition-submissions'] = {
    'title': 'Written submissions in opposition to a stay of execution pending appeal',
    'description': 'Judgment creditor’s written submissions in opposition to an application for stay of execution pending appeal: threshold point that the appeal was filed out of time (notice of appeal does not initiate an appeal; section 79 CPA, Order 43 rule 1 CPR, Acaye Jenesio v Abeditho Ventherina), non-service of the record-request letter and appeal papers (Order 49 rule 2, Order 5 rule 19(2) CPR, section 79(2) CPA, Order 43 rules 3 and 10 CPR), stay conditions under Order 43 rule 4(3) CPR not satisfied (Umeme v Rurihona; Lawrence Musiitwa v Eunice Busingye), balance of convenience and fruits of judgment, with prayer for dismissal with costs and for execution to proceed.',
    'fields': list(dict.fromkeys(f for _, text, _ in STAY_EXECUTION_OPPOSITION_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['judicial-review-notice-motion'] = {
    'title': 'Notice of motion for judicial review (prerogative orders)',
    'description': 'Applicant’s notice of motion for judicial review in the High Court (Civil Division) under section 37 of the Judicature Act, Cap. 16, section 98 of the Civil Procedure Act, Cap. 282 and the Judicature (Judicial Review) Rules, 2009 as amended: caption identifying the public body and the impugned decision(s), orders sought (declaration of illegality, ultra vires; declarations on natural justice and irrationality; certiorari quashing the decision; prohibition and injunction restraining implementation; general damages; costs), grounds (public authority amenable to review, excess of jurisdiction, breach of the audi alteram partem rule and duty to act fairly, legitimate expectation, irrationality, exhaustion of remedies, absence of unreasonable delay), and evidence and hearing directions. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in JUDICIAL_REVIEW_NOTICE_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

TEMPLATES['human-rights-enforcement-motion'] = {
    'title': 'Notice of motion for enforcement of fundamental human rights and freedoms',
    'description': 'Applicant’s notice of motion under Article 50 of the 1995 Constitution, the Human Rights (Enforcement) Act, section 33 of the Judicature Act, Cap. 16 and section 98 of the Civil Procedure Act, Cap. 282: declarations of violation of specified rights by state agents, responsibility and/or vicarious liability of the respondent, general/exemplary/aggravated damages, interest, a permanent injunction against repetitive unlawful conduct, and costs. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in HUMAN_RIGHTS_ENFORCEMENT_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['caveat-removal-motion'] = {
    'title': 'Notice of motion to remove a caveat from a certificate of title',
    'description': 'Purchaser/registered proprietor’s notice of motion under sections 123, 124, 126, 129, 161 and 172 of the Registration of Titles Act, Cap. 240, section 98 of the Civil Procedure Act, Cap. 282 and Order 52 rules 1 to 3 of the Civil Procedure Rules: vacate/remove the caveat lodged by the caveator, consequential order directing the Commissioner Land Registration to effect the removal in the register, compensation for a caveat lodged without reasonable cause, and costs. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in CAVEAT_REMOVAL_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

TEMPLATES['vehicle-seizure-release-motion'] = {
    'title': 'Ex parte notice of motion for release of a motor vehicle held by the police',
    'description': 'Asset-finance or registered-owner applicant’s ex parte notice of motion under section 98 of the Civil Procedure Act, Cap. 282 and Order 52 rules 1 to 3 of the Civil Procedure Rules: order directing the police to release and hand over a motor vehicle (registration and chassis number) to the applicant’s authorised agent, with costs in the cause. Advocate-/agent-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in VEHICLE_SEIZURE_RELEASE_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['mental-health-adjudication-motion'] = {
    'title': 'Notice of motion for adjudication of a person as a person of unsound mind and appointment of a manager of his or her estate',
    'description': 'Informant/relative’s notice of motion under section 60 of the Mental Health Act, Cap. 308, section 98 of the Civil Procedure Act, Cap. 282 and Order 52 rules 1, 2 and 3 of the Civil Procedure Rules: order adjudging a person of unsound mind and vesting management of his or her affairs and estate in a named manager until a stated condition or event, with no orders as to costs. Advocate-/applicant-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in MENTAL_HEALTH_ADJUDICATION_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['nira-disclosure-motion'] = {
    'title': 'Notice of motion against NIRA for disclosure of specified national identification registration records',
    'description': 'Applicant’s notice of motion under sections 65 and 67 of the Registration of Persons Act, Cap. 332, Regulation 3(6) of the Registration of Persons (Access and Use of Information) Regulations, 2015, sections 11(2), 206(5) and 207 of the Magistrates Courts Act, Cap. 19 and Order 52 rules 1, 2 and 3 of the Civil Procedure Rules: order directing the National Identification and Registration Authority to provide certified copies of the original national identification registration application forms of specifically identified persons (with name, NIN and date of birth), for use in specified pending proceedings. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in NIRA_DISCLOSURE_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

TEMPLATES['distress-for-rent-certificate-motion'] = {
    'title': 'Notice of motion for a special certificate to levy distress for rent arrears',
    'description': 'Landlord’s (or instructed bailiff/auctioneer’s) notice of motion under section 2 of the Distress for Rent (Bailiffs) Act, Cap. 76, Order 52 rules 1 and 3 of the Civil Procedure Rules and section 98 of the Civil Procedure Act, Cap. 282: order granting a special certificate authorising distress for unpaid rent arrears in respect of specified premises, with optional vacant possession and costs; ex parte only on full, frank disclosure. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in DISTRESS_FOR_RENT_CERTIFICATE_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['tenant-lockout-re-entry-motion'] = {
    'title': 'Notice of motion for an order of re-entry and injunction after a landlord lockout',
    'description': 'Tenant’s notice of motion (under section 3A of the Judicature Act, Cap. 13 and section 98 of the Civil Procedure Act, Cap. 282, as printed on the application): order of re-entry into let premises locked out by the landlord without justification, and a temporary or permanent injunction restraining the landlord and agents from interfering with quiet possession, with costs. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in TENANT_LOCKOUT_RE_ENTRY_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['review-of-decree-motion'] = {
    'title': 'Notice of motion for review of a decree or order (Order 46 CPR)',
    'description': 'Decree-holder’s or aggrieved party’s notice of motion under section 82, 98 and 99 of the Civil Procedure Act, Cap. 282 and Order 46 rules 1, 2, 4 and 8 of the Civil Procedure Rules, S.I. 71-1: review of a decree or order (including a consent decree) on grounds of discovery of new and important evidence, a mistake or error apparent on the face of the record, or any other sufficient reason analogous thereto (as in Re Nakivubo Chemists (U) Ltd (1988) HCB 311), with supporting affidavit, applicant’s summary of evidence and a consequential-directions prayer. Advocate-drawn application; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in REVIEW_OF_DECREE_MOTION_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}
TEMPLATES['election-petition-expunge-affidavits-submissions'] = {
    'title': 'Written submissions in support of an application to strike out and expunge affidavits filed in an election petition without service or leave',
    'description': 'Successful-party’s written submissions in support of a notice of motion seeking to strike out and expunge affidavits (and attachments) placed on the election petition record after the answers were filed, without leave of court and without service: Local Governments Act, Cap. 138, sections 150(4), 154(2) and 189; Parliamentary Elections (Election Petitions) Rules, S.I. 141-2, rules 4(8) and 17; Order 6 rule 2 CPR; Article 28 of the Constitution; Electoral Commission & Another v Bakireke [2009] UGCA 12; Mutembuli Yusuf (EP 13/2016, CA 43/2016); Isabirye Iddi (EP 9/2016); pronouncing ECCMIS upload as no substitute for service, with a deemed-closed prayer on the pleadings. Applicant-drawn submissions; not court-issued.',
    'fields': list(dict.fromkeys(f for _, text, _ in ELECTION_PETITION_EXPUNGE_AFFIDAVITS_SUBMISSIONS_SECTIONS for f in _re.findall(r'\{\{([^{}]+)\}\}', text)))}

from .worked_formats import WORKED_FORMAT_TEMPLATES
TEMPLATES.update(WORKED_FORMAT_TEMPLATES)
