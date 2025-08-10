from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
import json

def get_legal_advice(description):
    """Generate specific legal advice based on keywords"""
    desc_lower = description.lower()
    
    # Theft/Robbery cases
    if any(word in desc_lower for word in ['rob', 'theft', 'steal', 'stolen', 'robbed', 'burglar', 'bike']):
        return {
            'summary': 'This is a theft/robbery case requiring immediate police action and potential civil recovery.',
            'detailed_advice': '''**IMMEDIATE ACTIONS REQUIRED:**

**1. Police Report (URGENT - Do This First)**
• File FIR (First Information Report) at nearest police station immediately
• Provide detailed description: time, location, thief description, bike details
• Get copy of FIR number for all future proceedings
• Cooperate fully with investigating officer

**2. Evidence Collection**
• CCTV footage from bus stand and nearby shops/buildings
• Witness statements from people who saw the incident
• Photos of the location where theft occurred
• Your bike registration certificate and purchase receipt

**3. Legal Rights Under Indian Law**
• **IPC Section 379**: Simple theft (up to 3 years imprisonment)
• **IPC Section 392**: Robbery with force (up to 10 years imprisonment)
• Right to compensation under Victim Compensation Scheme
• Civil suit for damages and property value recovery

**4. Recovery Process**
• Police investigation and potential bike recovery
• Insurance claim if bike was insured against theft
• Court-ordered restitution from convicted thief
• State victim compensation (₹1-3 lakhs typically available)

**5. Follow-up Actions**
• Regular follow-up with investigating officer
• Provide any additional evidence found
• Monitor case progress and court dates
• Consider civil suit if criminal case doesn't provide full compensation''',
            'possible_outcomes': '• **Criminal Prosecution**: Thief arrested, prosecuted, potential imprisonment\n• **Property Recovery**: Police may recover your bike during investigation\n• **Compensation**: Court-ordered restitution from convicted thief\n• **Insurance Payout**: If bike was insured against theft\n• **Victim Compensation**: State compensation for crime victims',
            'recommended_actions': '• **IMMEDIATE**: File FIR at police station with all details\n• **TODAY**: Contact insurance company if bike was insured\n• **THIS WEEK**: Collect witness information and CCTV footage\n• **ONGOING**: Follow up with police regularly on case progress\n• **IF NEEDED**: Consult criminal lawyer if case not progressing',
            'cultural_notes': 'In India, theft cases are taken seriously. Police are required to register FIR for cognizable offenses like theft. Victim compensation schemes vary by state.',
            'confidence_level': 'High',
            'clarifying_questions': [
                'Have you filed an FIR with the police yet?',
                'Do you have witnesses who saw the robbery?',
                'Was your bike insured against theft?',
                'Do you have bike registration and purchase documents?',
                'Are there CCTV cameras at the bus stand?',
                'Did the robber use any weapon or violence?'
            ]
        }
    
    elif any(word in desc_lower for word in ['consumer', 'fraud', 'scam', 'defective', 'warranty', 'refund']):
        return {
            'summary': 'This is a consumer protection matter under Consumer Protection Act 2019.',
            'detailed_advice': '''**YOUR CONSUMER RIGHTS:**

**1. Legal Protections Under Consumer Protection Act 2019**
• Right to safety from hazardous goods and services
• Right to be informed about quality, quantity, price
• Right to choose from variety of goods at competitive prices
• Right to seek redressal for unfair trade practices

**2. Available Remedies**
• Replacement or repair of defective products
• Refund of purchase price with interest
• Compensation for losses and mental agony
• Punitive damages for gross negligence or malafide intent

**3. Complaint Filing Process**
• **District Consumer Forum**: For claims up to ₹1 crore
• **State Consumer Commission**: For claims ₹1-10 crore
• **National Consumer Commission**: For claims above ₹10 crore
• **Online Filing**: Use e-Daakhil portal for digital complaints

**4. Time Limits and Fees**
• File complaint within 2 years of cause of action
• Extension up to 3 years with sufficient cause
• Minimal court fees (₹100-5000 depending on claim value)

**5. Required Documentation**
• Purchase receipt/bill/invoice
• Warranty/guarantee documents
• Communication with seller/manufacturer
• Evidence of defect or unfair practice''',
            'possible_outcomes': '• **Direct Settlement**: Business agrees to refund/replace voluntarily\n• **Consumer Forum Order**: Compensation, replacement, or refund\n• **Punitive Damages**: Additional compensation for unfair practices\n• **Business License Action**: Regulatory action against fraudulent business\n• **Class Action**: If multiple consumers affected by same issue',
            'recommended_actions': '• **FIRST**: Contact business customer service for direct resolution\n• **IF REFUSED**: Send legal notice through lawyer\n• **FORMAL COMPLAINT**: File in appropriate Consumer Forum\n• **EVIDENCE**: Gather all bills, warranties, communication records\n• **HELPLINE**: Call National Consumer Helpline 1915 for guidance',
            'cultural_notes': 'Consumer forums in India are designed to be accessible to common people. Many provide assistance in local languages.',
            'confidence_level': 'High',
            'clarifying_questions': [
                'What specific product or service caused the problem?',
                'What is the monetary value of your loss?',
                'Do you have purchase receipts and warranty documents?',
                'Have you contacted the business for resolution?',
                'When did you first discover the problem?'
            ]
        }
    
    elif any(word in desc_lower for word in ['fired', 'job', 'work', 'employer', 'discrimination', 'salary', 'harassment']):
        return {
            'summary': 'This involves employment law and workplace rights under Indian labor laws.',
            'detailed_advice': '''**YOUR EMPLOYMENT RIGHTS:**

**1. Key Labor Laws Protecting You**
• **Industrial Disputes Act 1947**: Wrongful termination protection
• **Payment of Wages Act 1936**: Timely salary payment
• **Sexual Harassment Act 2013**: Workplace harassment protection
• **Contract Labour Act 1970**: Contract worker rights
• **Employees Provident Fund Act**: PF and gratuity rights

**2. Wrongful Termination Rights**
• Notice period as per appointment letter (usually 30-90 days)
• Retrenchment compensation (15 days salary per year of service)
• Gratuity if you worked 5+ years (15 days salary per year)
• Settlement of PF, ESI, and other statutory dues

**3. Complaint Mechanisms**
• **Internal Committee**: For sexual harassment complaints
• **Labor Commissioner**: For wage disputes and wrongful termination
• **Industrial Tribunal**: For major labor disputes
• **EPFO**: For PF-related issues
• **Police**: For criminal harassment or document forgery

**4. Essential Documentation**
• Appointment letter and employment contract
• Salary slips and bank statements showing payments
• Performance appraisals and any warning letters
• Email communications and witness contact information
• PF account details and service records

**5. Immediate Steps**
• Preserve all work emails and documents before losing access
• File complaints with appropriate authorities within time limits
• Demand proper settlement of all dues in writing
• Seek legal consultation for complex cases''',
            'possible_outcomes': '• **Reinstatement**: Return to job with full back wages and benefits\n• **Monetary Settlement**: Compensation for wrongful termination\n• **Negotiated Severance**: Better exit package through legal pressure\n• **Criminal Case**: For harassment, forgery, or other criminal acts\n• **Regulatory Action**: Labor department investigation and penalties',
            'recommended_actions': '• **PRESERVE**: Save all work emails and documents immediately\n• **COMPLAIN**: File with Labor Commissioner and relevant authorities\n• **LEGAL NOTICE**: Send through lawyer demanding proper settlement\n• **UNION**: Contact trade union if your workplace has one\n• **CONCILIATION**: Attempt settlement through labor department mediation',
            'cultural_notes': 'Indian labor laws strongly protect workers. Many disputes can be resolved through conciliation before formal litigation.',
            'confidence_level': 'High',
            'clarifying_questions': [
                'What specific workplace issue occurred (termination/harassment/wage dispute)?',
                'Do you have your employment contract and recent salary slips?',
                'Are you still employed or were you terminated?',
                'Have you filed any internal complaints with HR?',
                'Do you have evidence (emails, documents, witnesses) of violations?'
            ]
        }
    
    else:
        return {
            'summary': 'This legal matter requires specific analysis based on applicable Indian laws.',
            'detailed_advice': f'''**GENERAL LEGAL GUIDANCE:**

You asked about: "{description}"

**1. Immediate Steps for Any Legal Issue**
• Document all facts, dates, people involved, and evidence
• Preserve all relevant documents, emails, and communications
• Identify witnesses and collect their contact information
• Research which specific laws apply to your situation

**2. Legal Resources Available in India**
• **District Legal Services Authority (DLSA)**: Free legal aid for eligible persons
• **State Bar Council**: Lawyer referrals and fee guidelines
• **Lok Adalat**: Alternative dispute resolution for faster, cheaper solutions
• **Online Legal Portals**: Basic legal information and document templates

**3. Professional Legal Consultation**
• Consult with qualified lawyer specializing in your specific legal area
• Many lawyers offer free initial consultation (15-30 minutes)
• Legal aid available for people with annual income below ₹3 lakhs
• Consider mediation or arbitration before expensive court litigation

**4. Important Considerations**
• Most legal matters have limitation periods (time limits for filing cases)
• Costs of litigation should be weighed against potential recovery
• Alternative dispute resolution often faster and cheaper than courts
• Document everything - courts rely heavily on written evidence''',
            'possible_outcomes': '• **Negotiated Settlement**: Resolution through direct discussion or mediation\n• **Court Judgment**: Favorable or unfavorable verdict after trial\n• **Monetary Compensation**: Damages awarded if you win the case\n• **Injunctive Relief**: Court order stopping harmful actions\n• **Alternative Resolution**: Lok Adalat or arbitration settlement',
            'recommended_actions': '• **DOCUMENT**: Maintain detailed written records of all relevant facts\n• **CONSULT**: Speak with qualified attorney specializing in your issue\n• **RESEARCH**: Understand your legal rights and available remedies\n• **TIMELINE**: Be aware of limitation periods for your type of case\n• **COST-BENEFIT**: Evaluate legal costs versus potential recovery',
            'cultural_notes': 'India has extensive legal aid programs. Many legal issues can be resolved through community mediation or Lok Adalats.',
            'confidence_level': 'Basic',
            'clarifying_questions': [
                'What specific legal issue are you facing?',
                'What outcome are you hoping to achieve?',
                'Do you have documentation related to your case?',
                'Have you attempted to resolve this matter directly?',
                'What is your location/state for jurisdiction purposes?'
            ]
        }

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_query(request):
    try:
        data = request.data
        title = data.get('title', 'Legal Query')
        description = data.get('description', 'No description provided')
        
        # Enhanced legal response based on keywords
        legal_advice = get_legal_advice(description)
        
        response_data = {
            'query': {
                'id': 1,
                'title': title,
                'description': description,
                'status': 'COMPLETED',
                'created_at': timezone.now().isoformat()
            },
            'advice': {
                'id': 1,
                'summary': legal_advice['summary'],
                'detailed_advice': legal_advice['detailed_advice'],
                'possible_outcomes': legal_advice['possible_outcomes'],
                'recommended_actions': legal_advice['recommended_actions'],
                'cultural_notes': legal_advice['cultural_notes'],
                'disclaimer': 'This is AI-generated legal information, not legal advice. Always consult with a qualified attorney.',
                'clarifying_questions': legal_advice.get('clarifying_questions', []),
                'follow_up_needed': len(legal_advice.get('clarifying_questions', [])) > 0
            },
            'processing_time': 0.2,
            'confidence_level': legal_advice['confidence_level']
        }
        
        return Response(response_data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {'error': f'Error: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_queries(request):
    return Response({'results': []}, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_dashboard(request):
    return Response({
        'user_info': {
            'username': request.user.username,
            'email': request.user.email,
            'member_since': '2024-01-01'
        },
        'statistics': {
            'total_queries': 0,
            'pending_queries': 0,
            'completed_queries': 0
        },
        'recent_queries': []
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    return Response({
        'status': 'healthy',
        'timestamp': timezone.now().isoformat()
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_categories(request):
    return Response([
        {'id': 1, 'name': 'Criminal Law'},
        {'id': 2, 'name': 'Employment Law'},
        {'id': 3, 'name': 'Family Law'}
    ], status=status.HTTP_200_OK)