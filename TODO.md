# TODO: Verify Claim Workflow with S3 Integration

## Backend Changes Made
- [x] Modified `create_claim` endpoint to upload claim data as JSON to S3
- [x] Modified `update_claim_details` endpoint to upload updated details as JSON to S3
- [x] Modified `preview_pdf` endpoint to upload generated PDF report to S3

## Testing Checklist
- [ ] Test claim creation endpoint - verify PostgreSQL save + S3 upload
- [ ] Test claim details update endpoint - verify PostgreSQL update + S3 upload
- [ ] Test PDF preview endpoint - verify PDF generation + S3 upload + download
- [ ] Verify S3 file structure: {claim_number}/claim_data.json, {claim_number}/claim_details.json, {claim_number}/claim_verification_report.pdf
- [ ] Test error handling when S3 upload fails (should not break main functionality)
- [ ] Test frontend integration with updated backend

## Files Modified
- backend/app/api/routers/claims.py
- backend/app/api/routers/forms.py

## Next Steps
- Run backend server and test endpoints
- Verify S3 bucket has correct files uploaded
- Test frontend workflow end-to-end
